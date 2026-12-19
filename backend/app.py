import socket
import os
import uuid
from datetime import date
from functools import wraps

from flask import Flask, jsonify, request, g
from flask_cors import CORS
from werkzeug.security import check_password_hash, generate_password_hash

from data import USERS, ITEMS, CLAIMS, TOKENS, CATEGORIES, next_id

app = Flask(__name__)
CORS(app)


# helpers
def today():
    return date.today().isoformat()


def error(message, code):
    return jsonify({"error": message}), code


def public_user(u):
    return {k: v for k, v in u.items() if k != "password"}


def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        token = header.replace("Bearer ", "", 1).strip()
        user_id = TOKENS.get(token)
        if not user_id or user_id not in USERS:
            return error("Please login first", 401)
        g.user = USERS[user_id]
        return f(*args, **kwargs)
    return wrapper


def require_admin(f):
    @wraps(f)
    @require_auth
    def wrapper(*args, **kwargs):
        if g.user["role"] != "admin":
            return error("Admin only", 403)
        return f(*args, **kwargs)
    return wrapper


def is_admin():
    return g.user["role"] == "admin"


def item_view(item):
    owner = USERS.get(item["owner_id"], {})
    out = dict(item)
    out["owner_name"] = owner.get("name", "Unknown")
    out["claim_count"] = sum(1 for c in CLAIMS.values() if c["item_id"] == item["id"])
    viewer = getattr(g, "user", None)
    can_see_contact = viewer and (
        viewer["role"] == "admin"
        or viewer["id"] == item["owner_id"]
        or any(c["item_id"] == item["id"] and c["claimant_id"] == viewer["id"]
               and c["status"] == "approved" for c in CLAIMS.values())
    )
    out["contact"] = (
        {"name": owner.get("name"), "email": owner.get("email"), "phone": owner.get("phone")}
        if can_see_contact else None
    )
    return out


def claim_view(claim):
    out = dict(claim)
    item = ITEMS.get(claim["item_id"])
    claimant = USERS.get(claim["claimant_id"], {})
    out["item_name"] = item["name"] if item else "(deleted item)"
    out["item_type"] = item["type"] if item else None
    out["claimant_name"] = claimant.get("name", "Unknown")
    return out


def validate_item(body, partial=False):
    required = ["type", "name", "category", "location", "date"]
    if not partial:
        missing = [f for f in required if not str(body.get(f, "")).strip()]
        if missing:
            return f"Missing field(s): {', '.join(missing)}"
    if "type" in body and body["type"] not in ("lost", "found"):
        return "type must be 'lost' or 'found'"
    if "category" in body and body["category"] not in CATEGORIES:
        return f"category must be one of {CATEGORIES}"
    if "status" in body and body["status"] not in ("open", "claimed", "returned"):
        return "status must be open, claimed or returned"
    return None


# health / meta
@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "host": socket.gethostname()})


@app.get("/api/categories")
def categories():
    return jsonify(CATEGORIES)


# auth
@app.post("/api/auth/register")
def register():
    body = request.get_json(silent=True) or {}
    name = body.get("name", "").strip()
    email = body.get("email", "").strip().lower()
    password = body.get("password", "")
    if not name or not email or len(password) < 6:
        return error("Name, email and a password of at least 6 characters are required", 400)
    if any(u["email"] == email for u in USERS.values()):
        return error("Email is already registered", 409)
    uid = next_id(USERS)
    USERS[uid] = {
        "id": uid, "name": name, "email": email,
        "password": generate_password_hash(password),
        "phone": body.get("phone", "").strip(), "role": "user", "created_at": today(),
    }
    token = uuid.uuid4().hex
    TOKENS[token] = uid
    return jsonify({"token": token, "user": public_user(USERS[uid])}), 201


@app.post("/api/auth/login")
def login():
    body = request.get_json(silent=True) or {}
    email = body.get("email", "").strip().lower()
    user = next((u for u in USERS.values() if u["email"] == email), None)
    if not user or not check_password_hash(user["password"], body.get("password", "")):
        return error("Wrong email or password", 401)
    token = uuid.uuid4().hex
    TOKENS[token] = user["id"]
    return jsonify({"token": token, "user": public_user(user)})


@app.post("/api/auth/logout")
@require_auth
def logout():
    token = request.headers.get("Authorization", "").replace("Bearer ", "", 1).strip()
    TOKENS.pop(token, None)
    return jsonify({"message": "Logged out"})


@app.get("/api/auth/me")
@require_auth
def me():
    return jsonify(public_user(g.user))


# users
@app.get("/api/users")
@require_admin
def list_users():
    return jsonify([public_user(u) for u in USERS.values()])


@app.get("/api/users/<int:uid>")
@require_auth
def get_user(uid):
    if uid not in USERS:
        return error("User not found", 404)
    if not is_admin() and g.user["id"] != uid:
        return error("Forbidden", 403)
    return jsonify(public_user(USERS[uid]))


@app.put("/api/users/<int:uid>")
@require_auth
def update_user(uid):
    if uid not in USERS:
        return error("User not found", 404)
    if not is_admin() and g.user["id"] != uid:
        return error("Forbidden", 403)
    body = request.get_json(silent=True) or {}
    user = USERS[uid]
    for field in ("name", "phone"):
        if field in body:
            user[field] = str(body[field]).strip()
    if body.get("password"):
        if len(body["password"]) < 6:
            return error("Password must be at least 6 characters", 400)
        user["password"] = generate_password_hash(body["password"])
    if is_admin() and body.get("role") in ("user", "admin"):
        user["role"] = body["role"]
    return jsonify(public_user(user))


@app.delete("/api/users/<int:uid>")
@require_auth
def delete_user(uid):
    if uid not in USERS:
        return error("User not found", 404)
    if not is_admin() and g.user["id"] != uid:
        return error("Forbidden", 403)
    # delete posts and claims from this user too
    their_items = [i for i, it in ITEMS.items() if it["owner_id"] == uid]
    for cid in [c for c, cl in CLAIMS.items()
                if cl["claimant_id"] == uid or cl["item_id"] in their_items]:
        del CLAIMS[cid]
    for iid in their_items:
        del ITEMS[iid]
    for t in [t for t, u in TOKENS.items() if u == uid]:
        del TOKENS[t]
    del USERS[uid]
    return jsonify({"message": "User deleted"})


# items
@app.get("/api/items")
@require_auth
def list_items():
    q = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "")
    type_ = request.args.get("type", "")
    status = request.args.get("status", "")
    result = []
    for item in ITEMS.values():
        text = f"{item['name']} {item['description']} {item['location']}".lower()
        if q and q not in text:
            continue
        if category and item["category"] != category:
            continue
        if type_ and item["type"] != type_:
            continue
        if status and item["status"] != status:
            continue
        result.append(item_view(item))
    result.sort(key=lambda i: i["created_at"], reverse=True)
    return jsonify(result)


@app.get("/api/items/mine")
@require_auth
def my_items():
    mine = [item_view(i) for i in ITEMS.values() if i["owner_id"] == g.user["id"]]
    return jsonify(sorted(mine, key=lambda i: i["created_at"], reverse=True))


@app.post("/api/items")
@require_auth
def create_item():
    body = request.get_json(silent=True) or {}
    problem = validate_item(body)
    if problem:
        return error(problem, 400)
    iid = next_id(ITEMS)
    ITEMS[iid] = {
        "id": iid, "owner_id": g.user["id"], "type": body["type"],
        "name": body["name"].strip(), "category": body["category"],
        "location": body["location"].strip(), "date": body["date"],
        "description": body.get("description", "").strip(),
        "image_url": body.get("image_url", "").strip(),
        "status": "open", "created_at": today(),
    }
    return jsonify(item_view(ITEMS[iid])), 201


@app.get("/api/items/<int:iid>")
@require_auth
def get_item(iid):
    if iid not in ITEMS:
        return error("Item not found", 404)
    return jsonify(item_view(ITEMS[iid]))


@app.put("/api/items/<int:iid>")
@require_auth
def update_item(iid):
    if iid not in ITEMS:
        return error("Item not found", 404)
    item = ITEMS[iid]
    if not is_admin() and item["owner_id"] != g.user["id"]:
        return error("Only the post owner can edit this post", 403)
    body = request.get_json(silent=True) or {}
    problem = validate_item(body, partial=True)
    if problem:
        return error(problem, 400)
    for field in ("type", "name", "category", "location", "date", "description", "image_url", "status"):
        if field in body:
            item[field] = body[field].strip() if isinstance(body[field], str) else body[field]
    return jsonify(item_view(item))


@app.delete("/api/items/<int:iid>")
@require_auth
def delete_item(iid):
    if iid not in ITEMS:
        return error("Item not found", 404)
    if not is_admin() and ITEMS[iid]["owner_id"] != g.user["id"]:
        return error("Only the post owner can delete this post", 403)
    for cid in [c for c, cl in CLAIMS.items() if cl["item_id"] == iid]:
        del CLAIMS[cid]
    del ITEMS[iid]
    return jsonify({"message": "Item deleted"})


# claims
@app.get("/api/claims")
@require_auth
def list_claims():
    scope = request.args.get("scope", "mine")
    status = request.args.get("status", "")
    uid = g.user["id"]
    if is_admin() and scope == "all":
        claims = list(CLAIMS.values())
    elif scope == "received":
        claims = [c for c in CLAIMS.values()
                  if c["item_id"] in ITEMS and ITEMS[c["item_id"]]["owner_id"] == uid]
    else:
        claims = [c for c in CLAIMS.values() if c["claimant_id"] == uid]
    if status:
        claims = [c for c in claims if c["status"] == status]
    claims.sort(key=lambda c: c["created_at"], reverse=True)
    return jsonify([claim_view(c) for c in claims])


@app.post("/api/claims")
@require_auth
def create_claim():
    body = request.get_json(silent=True) or {}
    iid = body.get("item_id")
    message = str(body.get("message", "")).strip()
    if iid not in ITEMS:
        return error("Item not found", 404)
    item = ITEMS[iid]
    if item["owner_id"] == g.user["id"]:
        return error("You cannot claim your own post", 400)
    if item["status"] == "returned":
        return error("This item has already been returned", 400)
    if not message:
        return error("Please write a short message as proof", 400)
    if any(c["item_id"] == iid and c["claimant_id"] == g.user["id"] and c["status"] == "pending"
           for c in CLAIMS.values()):
        return error("You already have a pending claim on this item", 409)
    cid = next_id(CLAIMS)
    CLAIMS[cid] = {
        "id": cid, "item_id": iid, "claimant_id": g.user["id"],
        "message": message, "status": "pending", "created_at": today(),
    }
    item["status"] = "claimed" if item["status"] == "open" else item["status"]
    return jsonify(claim_view(CLAIMS[cid])), 201


@app.get("/api/claims/<int:cid>")
@require_auth
def get_claim(cid):
    if cid not in CLAIMS:
        return error("Claim not found", 404)
    c = CLAIMS[cid]
    owner_id = ITEMS.get(c["item_id"], {}).get("owner_id")
    if not is_admin() and g.user["id"] not in (c["claimant_id"], owner_id):
        return error("Forbidden", 403)
    return jsonify(claim_view(c))


@app.put("/api/claims/<int:cid>")
@require_auth
def update_claim(cid):
    if cid not in CLAIMS:
        return error("Claim not found", 404)
    c = CLAIMS[cid]
    if c["claimant_id"] != g.user["id"]:
        return error("Only the claimant can edit this claim", 403)
    if c["status"] != "pending":
        return error("Only pending claims can be edited", 400)
    body = request.get_json(silent=True) or {}
    if str(body.get("message", "")).strip():
        c["message"] = body["message"].strip()
    return jsonify(claim_view(c))


@app.delete("/api/claims/<int:cid>")
@require_auth
def delete_claim(cid):
    if cid not in CLAIMS:
        return error("Claim not found", 404)
    c = CLAIMS[cid]
    if not is_admin() and c["claimant_id"] != g.user["id"]:
        return error("Forbidden", 403)
    del CLAIMS[cid]
    _refresh_item_status(c["item_id"])
    return jsonify({"message": "Claim deleted"})


@app.patch("/api/claims/<int:cid>/decision")
@require_admin
def decide_claim(cid):
    if cid not in CLAIMS:
        return error("Claim not found", 404)
    decision = (request.get_json(silent=True) or {}).get("decision")
    if decision not in ("approved", "rejected"):
        return error("decision must be 'approved' or 'rejected'", 400)
    c = CLAIMS[cid]
    c["status"] = decision
    if decision == "approved" and c["item_id"] in ITEMS:
        ITEMS[c["item_id"]]["status"] = "returned"
        # reject other claims on the same item
        for other in CLAIMS.values():
            if other["item_id"] == c["item_id"] and other["id"] != cid and other["status"] == "pending":
                other["status"] = "rejected"
    else:
        _refresh_item_status(c["item_id"])
    return jsonify(claim_view(c))


def _refresh_item_status(iid):
    item = ITEMS.get(iid)
    if not item or item["status"] == "returned":
        return
    pending = any(c["item_id"] == iid and c["status"] == "pending" for c in CLAIMS.values())
    item["status"] = "claimed" if pending else "open"


# dashboard
@app.get("/api/stats")
@require_auth
def stats():
    uid = g.user["id"]
    return jsonify({
        "total_posts": len(ITEMS),
        "returned_items": sum(1 for i in ITEMS.values() if i["status"] == "returned"),
        "pending_claims": sum(1 for c in CLAIMS.values() if c["status"] == "pending"),
        "my_posts": sum(1 for i in ITEMS.values() if i["owner_id"] == uid),
    })


@app.errorhandler(404)
def not_found(_):
    return error("Endpoint not found", 404)


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("DEBUG", "0") == "1"

    app.run(host=host, port=port, debug=debug)

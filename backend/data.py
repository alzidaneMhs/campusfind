# dummy data, we dont use database so everything is saved in dict
import os
from werkzeug.security import generate_password_hash

# USERS
USERS = {
    1: {
        "id": 1,
        "name": "Campus Security",
        "email": "admin@campusfind.id",
        "password": generate_password_hash(os.environ["ADMIN_PASSWORD"]),
        "phone": "022-7564108",
        "role": "admin",
        "created_at": "2026-11-01",
    },
    2: {
        "id": 2,
        "name": "Htet Wai Yan",
        "email": "htet@student.telkomuniversity.ac.id",
        "password": generate_password_hash(os.environ["DEMO_USER_PASSWORD"]),
        "phone": "0812-1111-2222",
        "role": "user",
        "created_at": "2026-11-05",
    },
    3: {
        "id": 3,
        "name": "Carrol Estevao Lay",
        "email": "carrol@student.telkomuniversity.ac.id",
        "password": generate_password_hash(os.environ["DEMO_USER_PASSWORD"]),
        "phone": "0813-3333-4444",
        "role": "user",
        "created_at": "2026-11-06",
    },
    4: {
        "id": 4,
        "name": "Faizal Musyarof",
        "email": "faizal@student.telkomuniversity.ac.id",
        "password": generate_password_hash(os.environ["DEMO_USER_PASSWORD"]),
        "phone": "0814-5555-6666",
        "role": "user",
        "created_at": "2026-11-07",
    },
}

# ITEMS (type: lost / found, status: open / claimed / returned)
CATEGORIES = ["ID Card", "Wallet", "Electronics", "Keys", "Bag", "Clothing", "Books", "Other"]

ITEMS = {
    1: {
        "id": 1, "owner_id": 2, "type": "lost", "name": "Student ID Card",
        "category": "ID Card", "location": "Library", "date": "2026-11-20",
        "description": "Blue lanyard, Telkom University student card, name Htet Wai Yan.",
        "image_url": "", "status": "open", "created_at": "2026-11-20",
    },
    2: {
        "id": 2, "owner_id": 3, "type": "found", "name": "Black Wallet",
        "category": "Wallet", "location": "Main Hall", "date": "2026-11-19",
        "description": "A black leather wallet was found near the main hall entrance.",
        "image_url": "", "status": "claimed", "created_at": "2026-11-19",
    },
    3: {
        "id": 3, "owner_id": 4, "type": "lost", "name": "AirPods Case",
        "category": "Electronics", "location": "Cafeteria", "date": "2026-11-18",
        "description": "White AirPods Pro case with a small scratch on the lid.",
        "image_url": "", "status": "open", "created_at": "2026-11-18",
    },
    4: {
        "id": 4, "owner_id": 2, "type": "found", "name": "Motorcycle Key",
        "category": "Keys", "location": "Parking Lot B", "date": "2026-11-22",
        "description": "Honda key with a red keychain.",
        "image_url": "", "status": "claimed", "created_at": "2026-11-22",
    },
    5: {
        "id": 5, "owner_id": 3, "type": "lost", "name": "Calculus Textbook",
        "category": "Books", "location": "Building TULT, Room 0605", "date": "2026-11-15",
        "description": "Thomas' Calculus, 14th edition, name written on first page.",
        "image_url": "", "status": "returned", "created_at": "2026-11-15",
    },
    6: {
        "id": 6, "owner_id": 4, "type": "found", "name": "Grey Hoodie",
        "category": "Clothing", "location": "Sport Center", "date": "2026-11-25",
        "description": "Grey hoodie size L, left on the bench after futsal.",
        "image_url": "", "status": "open", "created_at": "2026-11-25",
    },
}

# CLAIMS (status: pending / approved / rejected)
CLAIMS = {
    1: {
        "id": 1, "item_id": 2, "claimant_id": 4,
        "message": "It's mine, there is a KTM card with my name inside.",
        "status": "pending", "created_at": "2026-11-20",
    },
    2: {
        "id": 2, "item_id": 4, "claimant_id": 3,
        "message": "That's my Honda Beat key, red keychain with my initials.",
        "status": "pending", "created_at": "2026-11-23",
    },
    3: {
        "id": 3, "item_id": 5, "claimant_id": 2,
        "message": "I found this book in room 0605.",
        "status": "approved", "created_at": "2026-11-16",
    },
}

# login tokens, token: user_id
TOKENS = {}


def next_id(table):
    return max(table.keys(), default=0) + 1

# CampusFind

Lost & found web app for campus. Group 6 - IF-48-INT - Distributed and Cloud Computing.

Users can post lost/found items, search them, and claim an item. Admin (campus security) approves or rejects the claim.

- frontend: HTML, CSS, JavaScript
- backend: Python Flask (REST API)
- no database, data is stored in python dict (backend/data.py)

## How to run

Backend (port 5000)
```
cd backend
pip install -r requirements.txt
python app.py
```

Frontend (port 8080)
```
cd frontend
python -m http.server 8080
```

Then open http://localhost:8080

Test account:
- user: htet@student.telkomuniversity.ac.id / password123
- admin: admin@campusfind.id / admin123

If the backend is not on localhost, change the url in `frontend/js/config.js`.

## API

| Method | Endpoint | |
|---|---|---|
| POST | /api/auth/register | register |
| POST | /api/auth/login | login |
| GET | /api/users | get all users (admin) |
| GET, PUT, DELETE | /api/users/id | user detail, update, delete |
| GET | /api/items | get items, can filter with q, category, type, status |
| POST | /api/items | create post |
| GET, PUT, DELETE | /api/items/id | item detail, update, delete |
| GET | /api/claims | get claims |
| POST | /api/claims | submit claim |
| PUT, DELETE | /api/claims/id | edit / cancel claim |
| PATCH | /api/claims/id/decision | approve or reject (admin) |
| GET | /api/stats | data for dashboard |

## Run on EC2 (ubuntu)

```
sudo apt update
sudo apt install python3-pip python3-venv git -y
git clone <repo url>
cd campusfind/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

Don't forget to open port 5000 and 8080 in the security group.

## Todo
- image upload
- deploy with nginx + load balancer

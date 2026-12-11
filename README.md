
# CampusFind

CampusFind is a lost and found web application for campus.

- Group: 6
- Class: IF-48-INT
- Course: Distributed and Cloud Computing
- University: Telkom University

Users can post lost or found items, search for items, and submit claims. Administrators (campus security) can approve or reject claims.

## Team Members

| Name | Student ID |
|---|---|
| Muhammad Alzidane Mahesa | 103012440011 |
| Faizal Musyarof | 103012440014 |
| Carrol Estevao Lay | 103012450002 |
| Htet Wai Yan | 103012450003 |

## Technologies

- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask (REST API)
- Data Storage: Python dictionaries
- Version Control: Git and GitHub

## Features

- User registration and login
- Lost and found item posting
- Search and filter items
- Manage personal posts
- Submit and manage claims
- Admin claim approval and rejection
- Dashboard statistics
- Group members' profile page

## Project Structure

```text
campusfind/
├── backend/
│   ├── app.py
│   ├── data.py
│   └── requirements.txt
├── frontend/
│   ├── css/
│   ├── js/
│   ├── admin.html
│   ├── browse.html
│   ├── dashboard.html
│   ├── detail.html
│   ├── index.html
│   ├── my-claims.html
│   ├── my-posts.html
│   ├── post.html
│   └── team.html
├── .gitignore
└── README.md
```

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/alzidaneMhs/campusfind.git
cd campusfind
git switch assignment-12
```

### 2. Create a virtual environment

Windows CMD:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```cmd
python -m pip install -r backend\requirements.txt
```

### 4. Configure environment variables

Windows CMD:

```cmd
set ADMIN_PASSWORD=your_admin_password
set DEMO_USER_PASSWORD=your_user_password
```

Replace the placeholder values with your own passwords.

### 5. Run the backend

```cmd
cd backend
python app.py
```

Backend URL:

http://localhost:5000

### 6. Run the frontend

Open a separate terminal from the project root:

```cmd
cd frontend
python -m http.server 8080
```

Frontend URL:

http://localhost:8080

Keep both terminals running while using the application.

## API Configuration

The frontend API URL is configured in:

`frontend/js/config.js`

For local development, the frontend connects to:

```javascript
window.API_BASE = window.API_BASE || "http://localhost:5000";
```

For cloud deployment, configure the API URL to point to the deployed backend.

## Environment Variables

| Variable | Description |
|---|---|
| ADMIN_PASSWORD | Administrator account password |
| DEMO_USER_PASSWORD | Demo user account password |

Passwords are configured through environment variables and must not be committed to the repository.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register | Register a user |
| POST | /api/auth/login | User login |
| GET | /api/users | Get all users (admin) |
| GET, PUT, DELETE | /api/users/id | View, update or delete a user |
| GET | /api/items | Get and filter items |
| POST | /api/items | Create an item post |
| GET, PUT, DELETE | /api/items/id | View, update or delete an item |
| GET | /api/claims | Get claims |
| POST | /api/claims | Submit a claim |
| PUT, DELETE | /api/claims/id | Edit or cancel a claim |
| PATCH | /api/claims/id/decision | Approve or reject a claim |
| GET | /api/stats | Get dashboard statistics |

## Assignment 12 - PaaS Deployment

The planned cloud deployment architecture consists of:

- Frontend: Vercel
- Backend: Render
- Source Code: GitHub

### Deployment Status

- Group profile page: Completed
- Local application testing: Completed
- Backend deployment: Pending
- Frontend deployment: Pending

## Data Storage Limitations

CampusFind uses Python dictionaries for in-memory data storage instead of a database.

Changes made during application runtime may be lost when the backend restarts. This approach is intended for educational and demonstration purposes.

## Future Improvements

- Image upload functionality
- Persistent database storage
- Nginx and load balancer integration
- Improved application security

## Project Purpose

This application was developed as an academic group project for the Distributed and Cloud Computing course at Telkom University.

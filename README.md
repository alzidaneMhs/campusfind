
# CampusFind

CampusFind is a campus lost and found web application.

- Group: 6
- Class: IF-48-INT
- Course: Distributed and Cloud Computing
- University: Telkom University

## Live Application

- Frontend: https://campusfind-group6.vercel.app
- Backend: https://htetwaiyan.pythonanywhere.com

## Team Members

| Name | Student ID |
|---|---|
| Muhammad Alzidane Mahesa | 103012440011 |
| Faizal Musyarof | 103012440014 |
| Carrol Estevao Lay | 103012450002 |
| Htet Wai Yan | 103012450003 |

## Technologies

- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask REST API
- Data Storage: Python dictionaries
- Version Control: Git and GitHub
- Frontend Hosting: Vercel
- Backend Hosting: PythonAnywhere

## Features

- User registration and login
- Lost and found item posting
- Search and filter items
- Personal post management
- Claim submission and management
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
git clone -b assignment-12 https://github.com/alzidaneMhs/campusfind.git
cd campusfind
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

```cmd
set ADMIN_PASSWORD=your_admin_password
set DEMO_USER_PASSWORD=your_user_password
```

Replace the placeholders with your own passwords.

### 5. Run the backend

```cmd
cd backend
python app.py
```

Backend URL: http://localhost:5000

### 6. Configure the frontend

For local backend testing, change the API URL in
`frontend/js/config.js` to:

```javascript
window.API_BASE = window.API_BASE || "http://localhost:5000";
```

### 7. Run the frontend

Open a separate terminal from the project root:

```cmd
cd frontend
python -m http.server 8080
```

Frontend URL: http://localhost:8080

Keep both terminals running during local testing.

## Environment Variables

| Variable | Description |
|---|---|
| ADMIN_PASSWORD | Administrator account password |
| DEMO_USER_PASSWORD | Demo user account password |

Passwords must not be committed to GitHub.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register | Register user |
| POST | /api/auth/login | User login |
| GET | /api/users | Get all users (admin) |
| GET, PUT, DELETE | /api/users/id | Manage user |
| GET | /api/items | Get and filter items |
| POST | /api/items | Create item post |
| GET, PUT, DELETE | /api/items/id | Manage item |
| GET | /api/claims | Get claims |
| POST | /api/claims | Submit claim |
| PUT, DELETE | /api/claims/id | Manage claim |
| PATCH | /api/claims/id/decision | Approve or reject claim |
| GET | /api/stats | Dashboard statistics |

## Assignment 12 - PaaS Deployment

### Frontend Deployment

- Provider: Vercel
- Plan: Hobby (Free)
- Project: campusfind-group6
- Method: Vercel CLI
- Environment: Production
- Status: Successfully deployed

Production deployment command:

```bash
cd frontend
vercel --prod
```

### Backend Deployment

- Provider: PythonAnywhere
- Plan: Beginner (Free)
- Runtime: Python 3.12
- Framework: Flask
- Configuration: WSGI
- Virtual Environment: campusfind-env
- Status: Successfully deployed

### Deployment Architecture

Browser → Vercel Frontend → HTTPS REST API → PythonAnywhere Backend

### Deployment Status

- [x] Group members' profile page
- [x] Local application testing
- [x] Environment variable configuration
- [x] Backend cloud deployment
- [x] Frontend cloud deployment
- [x] Online application testing

## Limitations

CampusFind uses Python dictionaries for in-memory data
storage instead of a database. Runtime data and login
sessions may be lost when the backend restarts.

The free PythonAnywhere web application requires
monthly renewal to remain accessible.

## Future Improvements

- Image upload functionality
- Persistent database storage
- Nginx and load balancer integration
- Improved application security

## Project Purpose

This application was developed as an academic group
project for the Distributed and Cloud Computing
course at Telkom University.


## Assignment 13 - Twelve-Factor App

### 1. Codebase
CampusFind maintains its frontend and backend in a single Git
repository. Git is used for version control and tracking changes.

### 2. Dependencies
Python dependencies are explicitly declared in
`backend/requirements.txt` with pinned versions.
A Python virtual environment (.venv) is used to isolate dependencies.

Install dependencies:

```bash
python -m pip install -r backend/requirements.txt
```

### 3. Config
Development settings and passwords are managed through environment
variables instead of being hardcoded in the backend source code.

The configuration template is provided in `backend/.env.example`.

| Variable | Description |
|---|---|
| HOST | Backend server address |
| PORT | Backend server port |
| DEBUG | Enable or disable debugging |
| ADMIN_PASSWORD | Administrator password |
| DEMO_USER_PASSWORD | Demo user password |

### Running the Backend Locally (PowerShell)

```powershell
$env:HOST = "127.0.0.1"
$env:PORT = "5000"
$env:DEBUG = "0"
$env:ADMIN_PASSWORD = [System.Net.NetworkCredential]::new("", (Read-Host "Admin password" -AsSecureString)).Password
$env:DEMO_USER_PASSWORD = [System.Net.NetworkCredential]::new("", (Read-Host "Demo password" -AsSecureString)).Password

python backend/app.py
```

Health check: http://127.0.0.1:5000/api/health

Actual passwords must not be committed to the repository.


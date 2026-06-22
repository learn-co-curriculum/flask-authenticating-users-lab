# Flask Authenticating Users Lab

## Overview

This project demonstrates user authentication and session management using Flask, Flask-RESTful, and Flask sessions. Users can log in, remain authenticated across requests, verify their current session, and log out securely.

The application uses server-side sessions to track authenticated users and provides RESTful API endpoints for login, logout, and session verification.

---

## Features

* User login by username
* Session-based authentication
* Persistent user sessions
* Session verification endpoint
* User logout functionality
* RESTful API architecture
* SQLite database with SQLAlchemy ORM

---

## API Endpoints

### Login

**POST** `/login`

Authenticates a user and stores their user ID in the session.

#### Request

```json
{
  "username": "Steven"
}
```

#### Response

```json
{
  "id": 1,
  "username": "Steven"
}
```

Status Code: `200 OK`

---

### Logout

**DELETE** `/logout`

Removes the authenticated user's session.

#### Response

Status Code: `204 No Content`

---

### Check Session

**GET** `/check_session`

Checks whether a user is currently authenticated.

#### Authenticated Response

```json
{
  "id": 1,
  "username": "Steven"
}
```

Status Code: `200 OK`

#### Unauthenticated Response

```json
{}
```

Status Code: `401 Unauthorized`

---

## Technologies Used

* Python 3.8
* Flask
* Flask-RESTful
* Flask-SQLAlchemy
* Flask-Migrate
* SQLAlchemy
* SQLite
* Faker
* Pytest

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd flask-authenticating-users-lab
```

Create and activate the virtual environment:

```bash
pipenv install
pipenv shell
```

Install frontend dependencies:

```bash
npm install --prefix client
```

Set up the database:

```bash
cd server
python -m flask db upgrade
python seed.py
```

---

## Running the Application

Start the Flask server:

```bash
cd server
python app.py
```

In a separate terminal, start the React frontend:

```bash
npm start --prefix client
```

---

## Running Tests

From the project root:

```bash
python -m pytest
```

Expected result:

```text
3 passed
```

---

## Project Structure

```text
flask-authenticating-users-lab/
├── client/
├── server/
│   ├── app.py
│   ├── models.py
│   ├── seed.py
│   └── migrations/
├── README.md
└── Pipfile
```




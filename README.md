# 💰 Finance Data Processing Backend

## 🚀 Overview

This project is a backend system for a finance dashboard that supports user roles, financial records, and analytics.

It demonstrates API design, data modeling, authentication, and role-based access control.

---

## ⚙️ Tech Stack

* FastAPI
* SQLAlchemy
* SQLite
* JWT Authentication
* Passlib (bcrypt)

---

## 🔐 Features

* User management with roles (Admin, Analyst, Viewer)
* Secure authentication using JWT
* Role-based access control
* Financial records CRUD operations
* Dashboard analytics (summary, category, monthly)
* Input validation and error handling

---

## 📡 API Endpoints

### 🔑 Auth

* POST `/auth/login`

### 👤 Users

* POST `/users`

### 💰 Records

* POST `/records`
* GET `/records`
* PUT `/records/{id}`
* DELETE `/records/{id}`

### 📊 Dashboard

* GET `/dashboard/summary`
* GET `/dashboard/category`
* GET `/dashboard/monthly`

---

## 🚀 Setup Instructions

```bash
git clone <your-repo-link>
cd finance-backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## 🔐 Authentication Flow

1. Create user
2. Login to get JWT token
3. Use token in Swagger Authorize:
   Bearer <token>

---

## 🧠 Assumptions

* Single organization system
* Predefined roles (Admin, Analyst, Viewer)

---

## 🚧 Challenges

* Implementing role-based access control
* Handling database constraints and validation

---

## 💡 Future Improvements

* Docker support
* Redis caching
* Pagination improvements
* Unit testing

---

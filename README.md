# Student Management & Campus Navigator API

A FastAPI-based backend application that combines **Student Management**, **Campus Navigation**, **Weather Information**, and **JWT-Based Authentication**. The application uses **MongoDB Atlas** for cloud database storage and integrates with the **OpenWeatherMap API** to provide real-time weather information for campus locations.

---

## 🚀 Features

### 👨‍🎓 Student Management

- Add Student
- View All Students
- View Student by ID
- Update Student Information
- Delete Student
- Auto-Increment Student IDs using MongoDB Counter Collection
- Input Validation using Pydantic
- Exception Handling for Robust API Responses

### 🗺️ Campus Navigation
- Add Campus Places
- View All Campus Places
- Search Place by Name
- Calculate Distance Between Campus Locations
- Store Navigation Search History

### 🌦️ Weather Integration
- Real-Time Weather Information
- OpenWeatherMap API Integration
- Secure API Key Management using Environment Variables

### 🗄️ Database Integration
- MongoDB Atlas Cloud Database
- Students Collection
- Campus Places Collection
- Navigation History Collection

### 🔐 Authentication

- JWT (JSON Web Token) Authentication
- Secure Login Endpoint
- Bearer Token Authorization
- Protected Endpoints using JWT Verification
- Token-Based User Authentication

---

## Tech Stack

- Python
- FastAPI
- MongoDB Atlas
- PyMongo
- Pydantic
- Requests
- OpenWeatherMap API
- Python Dotenv
- Uvicorn

---

## 📂 Project Structure

```text
student-campus-api/
│
├── app/
│   ├── routes/
│   │   ├── navigator.py
│   │   └── students.py
│   │
│   ├── schemas/
│   │   └── schemas.py
│   │
│   ├── database.py
│   └── main.py
│
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### Create and activate a virtual environment

```bash
python -m venv myenv

# Windows
myenv\Scripts\activate

# Linux / Mac
source myenv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root directory:

```env
MONGO_URI=your_mongodb_connection_string

OPENWEATHER_API_KEY=your_openweathermap_api_key
```

---

## ▶️ Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

# 📌 API Endpoints

## Authentication APIs

| Method | Endpoint | Description |
|----------|----------|-------------|
| POST | `/login` | Login and generate JWT access token |

---

## Student Management APIs

| Method | Endpoint | Description |
|----------|----------|-------------|
| POST | `/students` | Add student |
| GET | `/students/` | Get all students (JWT Protected) |
| GET | `/student/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/student/{student_id}` | Delete student |

---

### Campus Navigation APIs

| Method | Endpoint | Description |
|----------|----------|-------------|
| POST | `/campus/places` | Add campus place |
| GET | `/campus/places` | Get all places |
| GET | `/campus/places/{place_name}` | Search place by name |
| GET | `/campus/distance/{from_place}/{to_place}` | Calculate distance |
| GET | `/campus/weather/{place_name}` | Get real-time weather |
| GET | `/campus/history` | View navigation history |

---

## 🔄 Project Workflow

```text
User
 ↓
Login
 ↓
JWT Token Generated
 ↓
Bearer Token Sent in Header
 ↓
FastAPI
 ↓
MongoDB Atlas
 ↓
OpenWeatherMap API
 ↓
JSON Response
```

---

## Key Enhancements

- JWT Authentication
- Bearer Token Authorization
- Secure Protected Routes
- Auto-Increment Student IDs
- Input Validation
- Exception Handling
- Real-Time Weather Integration
- Environment Variable Security

---


## Developed By

**Habeeb Unnisa**

Built using FastAPI, MongoDB Atlas, OpenWeatherMap API, and JWT Authentication to demonstrate backend development, database integration, API design, authentication, security, and real-world project architecture.
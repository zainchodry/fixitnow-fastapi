# 🛠️ FixItNow – Smart Home Repair Service Booking API

FixItNow is a RESTful API built with FastAPI to manage home repair bookings between customers and local technicians. This backend system handles service requests, technician scheduling, role-based authentication, and user reviews.

---

## 🚀 Features

- 🔐 JWT-based authentication (Admin, Customer, Technician)
- 🧑‍🔧 Technician management and service categories
- 📅 Customer bookings with time slot handling
- ✅ Booking status tracking (Pending, Accepted, Completed, Cancelled)
- 💬 Customer reviews and ratings for technicians
- 👮 Role-based access control

---

## 🧱 Tech Stack

- **FastAPI** – Backend framework
- **SQLAlchemy** – ORM
- **SQLite** – Lightweight DB (easy to set up)
- **Pydantic** – Data validation
- **Passlib + JWT** – Secure authentication

---

## 📁 Project Structure

```
fixitnow/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── auth.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   └── routers/
│       ├── users.py
│       ├── bookings.py
│       ├── technicians.py
│       └── reviews.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repo

```bash
git clone https://github.com/zainchodry/fixitnow-fastapi.git
cd fixitnow-fastapi
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set environment variables

Create a `.env` file:

```env
DATABASE_URL=sqlite:///./fixitnow.db
SECRET_KEY=your_secret_key_here
```

### 4️⃣ Run migrations (first-time)

```bash
from app.database import Base, engine
Base.metadata.create_all(bind=engine)
```

### 5️⃣ Run the server

```bash
uvicorn app.main:app --reload
```

---

## 🔑 Default Roles

- **Customer** – can book services & leave reviews
- **Technician** – assigned to bookings
- **Admin** – future support for dashboard access

---

## 📫 API Endpoints

| Method | Endpoint            | Description                   |
|--------|---------------------|-------------------------------|
| POST   | /auth/register      | Register new user             |
| POST   | /auth/login         | Login and get access token    |
| GET    | /users/me           | Get current user              |
| POST   | /technicians/       | Create technician             |
| GET    | /technicians/       | Get all technicians           |
| POST   | /bookings/          | Create a booking              |
| GET    | /bookings/me        | View your bookings            |
| POST   | /reviews/           | Submit a review               |

---

## 🧪 Testing

Use tools like **Postman** or **cURL** to test your API endpoints. Include the JWT token in headers:

```
Authorization: Bearer <your_token_here>
```

---

## 📜 License

This project is licensed under the MIT License.

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---
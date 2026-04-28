# 🚦 Smart Traffic Management System

A web-based system to simulate and manage traffic signals dynamically using design patterns and real-time interactions.

---

## 📌 Features

* 🔴🟡🟢 Traffic signal control (Red, Yellow, Green)
* 🚨 Emergency override system
* 🚗 Vehicle simulation (Car, Bus, Truck)
* 🧹 Clear all vehicles functionality
* 📡 Real-time signal updates
* 🧠 Uses design patterns:

  * State Pattern
  * Observer Pattern
  * Factory Method Pattern

---

## 🛠️ Tech Stack

* **Backend:** Django (Python)
* **Database:** SQLite
* **Frontend:** HTML, Bootstrap

---

## 📂 Project Structure

```
traffic-management-system/
│
├── manage.py
├── traffic_project/
│     ├── settings.py
│     ├── urls.py
│
├── traffic_app/
│     ├── models.py
│     ├── views.py
│     ├── templates/
```

---

## ▶️ How to Run the Project

1. Install Django

```
pip install django
```

2. Run migrations

```
python manage.py makemigrations
python manage.py migrate
```

3. Create admin user

```
python manage.py createsuperuser
```

4. Start server

```
python manage.py runserver
```

5. Open in browser

```
http://127.0.0.1:8000/
```

---

## 🔑 How to Use

1. Go to **Admin Panel**

```
http://127.0.0.1:8000/admin/
```

2. Add:

* Intersection
* Approaches (roads)

3. Open main page and:

* Change signals
* Trigger emergency
* Add vehicles
* Clear vehicles

---

## 🎯 Key Concepts Implemented

* **State Pattern:** Handles traffic signal changes (Red → Yellow → Green)
* **Observer Pattern:** Updates all roads during emergency
* **Factory Pattern:** Creates vehicles dynamically

---

## 📸 Output

* Interactive dashboard with signal controls
* Emergency highlight system
* Vehicle tracking per road

---

## 👩‍💻 Author

Ananya G Ambekar

---

## ⭐ Notes

This project demonstrates how software design patterns can be applied in real-world systems like traffic management to improve scalability, modularity, and efficiency.

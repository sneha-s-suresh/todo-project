# 🌿 TaskFlow - Django Todo Application

TaskFlow is a modern and professional Todo Management System built using Django Templates, Bootstrap, and MySQL. It helps users organize daily tasks, set priorities, track deadlines, manage profile images, and improve productivity through a clean and responsive interface.

---

## 📌 Project Overview

TaskFlow allows users to:

- Create and manage personal tasks
- Search tasks quickly
- Set priorities and due dates
- Upload profile pictures
- Access user-specific dashboards
- Store data in MySQL database
- Use static and media files effectively

---

## ✨ Features

### 🔐 User Authentication
- User Registration
- User Login
- User Logout
- User-specific task management

### 📝 Task Management (CRUD)
- Create Tasks
- View Tasks
- Edit Tasks
- Delete Tasks
- Mark tasks as Completed or Pending

### 🔍 Search Functionality
- Search tasks by title using Django ORM (`icontains`)

### 📊 Dashboard Statistics
- Total Tasks
- Completed Tasks
- Pending Tasks

### 🎯 Task Priorities
- High Priority 🔴
- Medium Priority 🟡
- Low Priority 🟢

### 📅 Due Date Management
- Add due dates for tasks
- Display deadlines on task cards

### 🖼️ Profile Image Upload
- Upload user profile pictures
- Display profile image in the application
- Default profile image support

### 📁 Static and Media Files
- Custom CSS styling
- Image management
- Media file handling using Django

### 🗄️ MySQL Database Integration
- Connected Django with MySQL
- Data stored and managed using MySQL tables

### 🎨 Professional User Interface
- Bootstrap 5 responsive design
- Modern card layouts
- Professional navigation bar
- Clean footer section
- Custom color palette

---

## 🎨 Color Palette

| Purpose | Color Code |
|----------|------------|
| Primary | `#4F6F52` |
| Secondary | `#A9B388` |
| Background | `#FEFAE0` |
| Cards | `#FFFFFF` |
| Text | `#2C3639` |

---

## 🛠️ Technologies Used

- Python 3
- Django
- MySQL
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Pillow (Image Upload Support)

---

## 📂 Project Structure

```text
todo1/
│
├── media/
│   └── profile_pics/
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   └── js/
│
├── templates/
│   ├── registration/
│   │   ├── login.html
│   │   └── signup.html
│   │
│   ├── todoapp/
│   │   ├── about.html
│   │   ├── home.html
│   │   ├── task_form.html
│   │   ├── task_list.html
│   │   └── confirm_delete.html
│   │
│   └── base.html
│
├── profiles/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── signals.py
│   └── views.py
│
├── todoapp/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── todoproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/taskflow.git
cd taskflow
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install django
pip install mysqlclient
pip install pillow
```

---

## 🗄️ MySQL Configuration

Create a database:

```sql
CREATE DATABASE taskflow_db;
```

Update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'taskflow_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

---

## ⚙️ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## ▶️ Run the Application

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000
```

---

## 📚 Django Concepts Covered

This project demonstrates:

### Core Django Concepts
- Django Project Structure
- Django Apps
- Models
- Views
- URL Routing
- Template Inheritance
- Forms
- Authentication System
- CRUD Operations
- Django ORM

### Advanced Topics Covered
- Django Searching
- MySQL Connection
- Static Files Management
- Media Files Management
- Profile Image Upload
- User Authentication

---

## 🔮 Future Enhancements

- Django Email Sending
- Session Management
- Cookie Management
- Django Caching
- Task Categories
- Dark Mode
- Custom 404 Page
- Deployment on Render

---

## 👩‍💻 Developed By

**Sneha Suresh**

Built as a Django learning project to understand real-world web application development using Django Templates, MySQL, Static & Media Files, and Authentication.

---

## ❤️ TaskFlow

> **"Organize your work, manage your priorities, and stay productive every day."**
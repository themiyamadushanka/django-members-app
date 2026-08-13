<div align="center">
📝 DevNotes - Django Blog App
A full-stack web application where users can seamlessly publish, read, and share blog posts.
Python

Django

Deployment
🌐 Live Demo • 🐛 Report Bug
</div>
📖 Overview
DevNotes is a modern, interactive blogging platform built with Python and Django. It is designed to allow users to easily add their own posts, view a feed of published content, and click into individual articles for detailed reading.
👨‍💻 Development Workflow
This project was built using a modern, rapid-development workflow:
 * Backend Engineering (Built by Me): The entire core system, including the Django application logic, ORM database models, URL routing, view controllers, and server configuration, was engineered from scratch.
 * Front-End UI/UX (AI-Assisted): The HTML structure, CSS styling, and mobile-first card layouts were generated using Claude (AI-assisted prototyping) to ensure a clean, professional user interface.
✨ Core Features
 * ✍️ Create Posts: Users can add new blog posts via an intuitive, secure form (/add).
 * 📱 Responsive Feed: A clean, mobile-first card layout that displays all user posts on the main feed.
 * 🔍 Dynamic Reading Views: Dedicated pages for individual articles, dynamically routed via their unique database IDs (/detail/<id>).
 * 🛡️ Graceful Empty States: Built-in UI fallback that displays a clean "No Data" message when the database is empty, avoiding blank screens.
 * ⚠️ Custom Error Handling: A fully styled 404 Page Not Found template configured for production (DEBUG = False).
🚀 Local Installation & Setup
If you want to run this project locally, follow these steps:
1. Clone the Repository
git clone [https://github.com/themiyamadushanka/django-members-app.git](https://github.com/themiyamadushanka/django-members-app.git)
cd django-members-app

2. Set Up a Virtual Environment
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Create the Database
Note: The actual database (db.sqlite3) is ignored via .gitignore for security. You must generate a fresh local database.
python manage.py makemigrations
python manage.py migrate

5. Launch the Server
python manage.py runserver

Visit http://127.0.0.1:8000/ in your browser to interact with the app.
🌐 Production Deployment
This application is currently deployed on PythonAnywhere using a WSGI interface.
To deploy updates to the live server:
 * SSH into the PythonAnywhere Bash Console.
 * Pull the latest main branch from GitHub.
 * Run python manage.py migrate to apply any new database changes.
 * Reload the WSGI server from the PythonAnywhere Web tab.
📄 License
This project is licensed under the MIT License.


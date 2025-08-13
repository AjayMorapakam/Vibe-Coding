# Django Mock Interview Portal

This project is a Django-based web application for mock technical interviews, focusing on programming and testing skills. It features a modern UI and interactive exam functionality for Python.

## Features

- **Home Page**: Choose between Programming and Testing sections.
- **Programming Section**: Select a language (with icons). For Python, view important topics and take a 30-question exam.
- **Testing Section**: Select a testing tool (with icons).
- **Python Topics Page**: Quick links to essential Python documentation and tutorials.
- **Python Exam**:
  - 30 mandatory questions (10 MCQs, 10 coding, 10 technical/written)
  - Auto-scoring for MCQs and some coding questions
  - 15-minute timer
  - Score displayed after submission
  - Modern, responsive UI

## How to Run

1. **Install dependencies** (if not already):
   ```powershell
   pip install django
   ```
2. **Run the Django server**:
   ```powershell
   python manage.py runserver
   ```
3. **Open your browser** and go to [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Project Structure

```
app/
    views.py
    urls.py
    settings.py
    ...
templates/
    home.html
    programming.html
    testing.html
    python_topics.html
    python_exam.html
manage.py
db.sqlite3
```

## Customization
- To add more languages, tools, or exams, edit the templates and views in the `app` folder.
- To extend auto-scoring, update the logic in `views.py`.

## Version Control
To initialize a git repository:
```powershell
git init
git add .
git commit -m "Initial commit: Django mock interview portal"
```

## License
MIT (or your preferred license)

---
Created with GitHub Copilot and Django best practices.

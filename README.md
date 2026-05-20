# 🏋️ Training Tracker

A personal workout tracking web application built with Python and Flask.
Allows users to log exercises, track progress, and view training statistics.

## 📸 Preview

<!-- Aquí añadiremos una captura de pantalla después -->

## ✨ Features

- Log workouts with exercise name, sets, reps, weight and duration
- View full workout history sorted by date
- Delete individual workout entries
- View basic statistics (total workouts, most frequent exercise)
- Clean and responsive design with Bootstrap 5

## 🛠️ Tech Stack

- **Backend:** Python 3 + Flask
- **Database:** SQLite + SQLAlchemy
- **Frontend:** HTML5 + Bootstrap 5 + Jinja2 templates

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed
- Git installed

### Installation

1. Clone the repository
```bash
   git clone git@github.com:tu-usuario/training-tracker.git
   cd training-tracker
```

2. Create and activate virtual environment
```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   source venv/bin/activate      # Mac/Linux
```

3. Install dependencies
```bash
   pip install -r requirements.txt
```

4. Run the application
```bash
   python app.py
```

5. Open your browser at `http://127.0.0.1:5000`

## 📁 Project Structure
training-tracker/
│
├── app.py              # Main Flask application and routes
├── models.py           # Database models (SQLAlchemy)
├── requirements.txt    # Project dependencies
│
├── templates/          # HTML templates (Jinja2)
│   ├── base.html       # Base template with navbar
│   ├── index.html      # Workout history page
│   ├── add.html        # Add workout form
│   └── stats.html      # Statistics page
│
└── static/
└── style.css       # Custom styles

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
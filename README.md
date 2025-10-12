# 🖥️ Django Dashboard – NRE Device Monitoring Frontend

This Django application provides the **frontend dashboard** for the **NRE Device Monitoring System**.  
It consumes device data from the Flask API (`http://127.0.0.1:5000/devices`) and displays key metrics, charts, and device lists in a professional, responsive dashboard UI.

---

## 🧱 Project Structure

```
django_dashboard/
├── dashboard/
│ ├── templates/
│ │ ├── index.html # Main dashboard UI
│ ├── views.py # Handles Flask API integration and data aggregation
│ ├── urls.py # App-specific URL configuration
│ ├── models.py # (Optional) For future database integration
│ └── tests.py # Unit tests
│
├── django_dashboard/
│ ├── settings.py # Global Django settings
│ ├── urls.py # Root URL configuration
│ └── wsgi.py # Deployment entry point
│
├── static/
│ ├── css/
│ │ ├── bootstrap.min.css
│ │ ├── bootstrap-icons.css
│ │ └── style.css # Custom dashboard styles
│ ├── js/
│ │ ├── bootstrap.bundle.min.js
│ │ └── chart.umd.js # Chart.js (offline)
│
├── templates/
│ └── base.html # Global base template (layout + navbar)
│
├── manage.py # Django management script
├── requirements.txt # Python dependencies
└── README.md # Documentation
```

---

## ⚙️ Features

-  Django-based frontend connected to Flask API  
-  Displays device data (Up/Down/Total) in KPI cards  
-  Interactive charts built with Chart.js (offline mode)  
-  Paginated device table with date & day columns  
-  Responsive design with Bootstrap and custom CSS  
-  Modular folder structure (templates + static + views separation)  
-  Helper functions for clean view logic  

---

## 🚀 Setup Instructions

### 1️⃣ Create and Activate Virtual Environment
```bash
python -m venv django_venv
source django_venv/bin/activate      # Linux / Mac
django_venv\Scripts\activate         # Windows
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run Server
```bash
python manage.py runserver
```
The dashboard will be available at:
```bash
http://127.0.0.1:8000/
```

## 🌐 Flask API Integration

### The Django app fetches data from the Flask API:

```bash
flask_api_url = "http://127.0.0.1:5000/devices"
```


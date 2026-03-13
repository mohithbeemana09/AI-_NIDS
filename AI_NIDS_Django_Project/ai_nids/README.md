# 🛡 AI-NIDS — AI-Powered Network Intrusion Detection System

A fully functional Django web application with trained ML models for detecting network intrusions in real-time.

---

## 🚀 Quick Start (Deploy on Your Laptop)

### Step 1 — Install Python (if not already)
Download Python 3.10+ from https://python.org

### Step 2 — Open Terminal / Command Prompt
Navigate to this folder:
```
cd ai_nids
```

### Step 3 — Install dependencies
```
pip install -r requirements.txt
```

### Step 4 — Train the ML Models
```
python train_model.py
```
This generates trained Random Forest & Decision Tree models inside `detector/ml_models/`

### Step 5 — Set up the database
```
python manage.py migrate
```

### Step 6 — Create admin user
```
python manage.py createsuperuser
```
(Or use default: username=`admin`, password=`admin123`)

### Step 7 — Run the server
```
python manage.py runserver
```

### Step 8 — Open in browser
- 🏠 Dashboard:  http://127.0.0.1:8000/
- 🔍 Analyze:    http://127.0.0.1:8000/analyze/
- 📋 Logs:       http://127.0.0.1:8000/logs/
- ⚙ Admin:      http://127.0.0.1:8000/admin/

---

## 🧠 ML Models

| Model | Accuracy | Speed |
|-------|----------|-------|
| Random Forest ⭐ | ~95% | Fast |
| Decision Tree | ~93% | Very Fast |

**Attack Types Detected:**
- Normal Traffic
- DoS (Denial of Service)
- DDoS (Distributed DoS)
- Port Scanning
- Brute Force
- Probe Attacks
- R2L (Remote to Local)
- U2R (User to Root)

---

## 📁 Project Structure

```
ai_nids/
├── manage.py
├── requirements.txt
├── train_model.py          ← Run this first to train models
├── db.sqlite3              ← Auto-created database
├── nids_project/
│   ├── settings.py
│   └── urls.py
└── detector/
    ├── models.py           ← DetectionLog database model
    ├── views.py            ← All backend logic
    ├── urls.py             ← URL routes
    ├── ml_predictor.py     ← ML inference engine
    ├── admin.py            ← Django admin config
    ├── ml_models/          ← Trained model files (.pkl)
    │   ├── random_forest.pkl
    │   ├── decision_tree.pkl
    │   ├── scaler.pkl
    │   └── label_encoder.pkl
    └── templates/
        └── detector/
            ├── dashboard.html
            ├── analyze.html
            └── logs.html
```

---

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/predict/` | POST | Predict from 41 features |
| `/api/simulate/` | GET | Simulate random traffic |
| `/api/stats/` | GET | Get live statistics |

### Example API call (predict):
```python
import requests, json

features = [0.0] * 41  # Replace with real values
response = requests.post('http://127.0.0.1:8000/api/predict/', 
    json={'features': features, 'model': 'RandomForest', 
          'src_ip': '192.168.1.1', 'dst_ip': '10.0.0.1'})
print(response.json())
```

---

## 🔐 Admin Panel
- URL: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

---

Built for Hackathon | AI + Cybersecurity | NSL-KDD & CICIDS2017 Datasets

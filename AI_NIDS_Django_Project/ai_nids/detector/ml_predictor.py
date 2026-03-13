import joblib
import numpy as np
import os

BASE = os.path.dirname(__file__)
MODEL_DIR = os.path.join(BASE, 'ml_models')

_rf = None
_dt = None
_scaler = None
_le = None
_features = None

def load_models():
    global _rf, _dt, _scaler, _le, _features
    if _rf is None:
        _rf = joblib.load(os.path.join(MODEL_DIR, 'random_forest.pkl'))
        _dt = joblib.load(os.path.join(MODEL_DIR, 'decision_tree.pkl'))
        _scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.pkl'))
        _le = joblib.load(os.path.join(MODEL_DIR, 'label_encoder.pkl'))
        _features = joblib.load(os.path.join(MODEL_DIR, 'features.pkl'))

def get_features():
    load_models()
    return _features

def predict(features_array, model_name='RandomForest'):
    load_models()
    X = np.array(features_array).reshape(1, -1)
    X_scaled = _scaler.transform(X)
    if model_name == 'DecisionTree':
        model = _dt
    else:
        model = _rf
    pred = model.predict(X_scaled)[0]
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(X_scaled)[0]
        confidence = float(np.max(proba))
    else:
        confidence = 0.85
    label = _le.inverse_transform([pred])[0]
    severity = get_severity(label, confidence)
    return {'prediction': label, 'confidence': round(confidence * 100, 2), 'severity': severity}

def get_severity(label, confidence):
    if label == 'Normal':
        return 'LOW'
    if label in ['U2R', 'R2L']:
        return 'CRITICAL'
    if label in ['DDoS', 'DoS']:
        return 'HIGH' if confidence > 0.8 else 'MEDIUM'
    if label in ['BruteForce']:
        return 'HIGH'
    if label in ['PortScan', 'Probe']:
        return 'MEDIUM'
    return 'LOW'

def simulate_traffic():
    """Generate random simulated traffic for live demo."""
    import random
    load_models()
    vals = np.random.randn(len(_features)).tolist()
    src_ip = f"{random.randint(10,192)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
    dst_ip = f"192.168.{random.randint(0,5)}.{random.randint(1,50)}"
    protocols = ['TCP', 'UDP', 'ICMP']
    result = predict(vals)
    result['src_ip'] = src_ip
    result['dst_ip'] = dst_ip
    result['protocol'] = random.choice(protocols)
    return result

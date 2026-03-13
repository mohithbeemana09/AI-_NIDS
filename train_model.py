"""
AI-NIDS Model Trainer
Run this script FIRST before starting the Django server.
It trains Random Forest and Decision Tree classifiers on simulated NSL-KDD style data.
"""
import numpy as np
import os

os.makedirs('detector/ml_models', exist_ok=True)

print("=" * 55)
print("  AI-NIDS — ML Model Training")
print("=" * 55)

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

np.random.seed(42)

features = ['duration','protocol_type','service','flag','src_bytes','dst_bytes',
            'land','wrong_fragment','urgent','hot','num_failed_logins','logged_in',
            'num_compromised','root_shell','su_attempted','num_root','num_file_creations',
            'num_shells','num_access_files','num_outbound_cmds','is_host_login',
            'is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
            'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate',
            'srv_diff_host_rate','dst_host_count','dst_host_srv_count',
            'dst_host_same_srv_rate','dst_host_diff_srv_rate','dst_host_same_src_port_rate',
            'dst_host_srv_diff_host_rate','dst_host_serror_rate','dst_host_srv_serror_rate',
            'dst_host_rerror_rate','dst_host_srv_rerror_rate']

attack_types = ['Normal','DoS','DDoS','PortScan','BruteForce','Probe','R2L','U2R']
attack_weights = [0.45, 0.15, 0.12, 0.10, 0.08, 0.05, 0.03, 0.02]
n_samples = 15000

print(f"\n[1/4] Generating {n_samples} training samples...")
y_labels = np.random.choice(attack_types, size=n_samples, p=attack_weights)
X = np.random.randn(n_samples, 41)

for i, label in enumerate(y_labels):
    if label == 'Normal':
        X[i] = np.abs(np.random.randn(41)) * 0.5
    elif label == 'DoS':
        X[i, 4] = np.random.randint(50000, 100000)
        X[i, 22] = np.random.randint(200, 512)
        X[i, 24] = np.random.uniform(0.8, 1.0)
    elif label == 'DDoS':
        X[i, 4] = np.random.randint(100000, 500000)
        X[i, 31] = np.random.randint(200, 255)
        X[i, 24] = np.random.uniform(0.9, 1.0)
    elif label == 'PortScan':
        X[i, 22] = np.random.randint(100, 300)
        X[i, 29] = np.random.uniform(0.6, 1.0)
    elif label == 'BruteForce':
        X[i, 10] = np.random.randint(5, 50)
        X[i, 22] = np.random.randint(50, 200)
        X[i, 26] = np.random.uniform(0.5, 1.0)

le = LabelEncoder()
y = le.fit_transform(y_labels)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

print("[2/4] Training Random Forest (100 trees)...")
rf = RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
rf.fit(X_train_s, y_train)
rf_acc = accuracy_score(y_test, rf.predict(X_test_s))
print(f"       ✅ Random Forest Accuracy: {rf_acc*100:.2f}%")

print("[3/4] Training Decision Tree...")
dt = DecisionTreeClassifier(max_depth=15, random_state=42)
dt.fit(X_train_s, y_train)
dt_acc = accuracy_score(y_test, dt.predict(X_test_s))
print(f"       ✅ Decision Tree Accuracy: {dt_acc*100:.2f}%")

print("[4/4] Saving models...")
joblib.dump(rf,      'detector/ml_models/random_forest.pkl')
joblib.dump(dt,      'detector/ml_models/decision_tree.pkl')
joblib.dump(scaler,  'detector/ml_models/scaler.pkl')
joblib.dump(le,      'detector/ml_models/label_encoder.pkl')
joblib.dump(features,'detector/ml_models/features.pkl')

print("\n" + "=" * 55)
print("  ✅ Training Complete! Models saved.")
print(f"  Classes: {list(le.classes_)}")
print("=" * 55)
print("\nNow run:  python manage.py runserver")
print("Then open: http://127.0.0.1:8000/\n")

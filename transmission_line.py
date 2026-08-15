"""
Transmission Line Fault Classification using Random Forest Classifier
Author: Electrical Engineering Portfolio
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# 1. Load Dataset
dataset_path = 'transmission_fault_data_all.csv'
print(f"Loading dataset from: {dataset_path}")
df = pd.read_csv(dataset_path)

# 2. Separate Inputs (Features) and Output (Target)
X = df[['Va', 'Vb', 'Vc', 'Ia', 'Ib', 'Ic']]
y = df['Fault_Type']

# 3. Split Dataset (80% Train, 20% Test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Train Random Forest Classifier
print("Training Random Forest Classifier...")
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# 5. Evaluate Performance
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred) * 100
print(f"\n==========================================")
print(f"Model Overall Accuracy: {acc:.2f}%")
print(f"==========================================\n")

print("Detailed Classification Report:")
print(classification_report(y_test, y_pred))

# 6. Plot Confusion Matrix
class_names = ['Normal', 'AG', 'BG', 'CG', 'AB', 'BC', 'CA', 'ABG', 'BCG', 'CAG', 'ABC', 'ABCG']
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=class_names, yticklabels=class_names)
plt.title('Transmission Line Fault Confusion Matrix', fontsize=14, weight='bold')
plt.xlabel('Predicted Class', fontsize=12)
plt.ylabel('Actual Class', fontsize=12)
plt.tight_layout()
plt.savefig('Confusion_Matrix_Python.png', dpi=300)
plt.show()
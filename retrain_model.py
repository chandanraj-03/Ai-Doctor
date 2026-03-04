import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle

def retrain_model(data_path='Training_Augmented.csv', model_path='svc.pkl'):
    print(f"Loading dataset from {data_path}...")
    df = pd.read_csv(data_path)
    
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]
    
    print(f"Dataset shape: {X.shape}")
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training SVC model...")
    svc = SVC(kernel='linear', probability=True)
    svc.fit(X_train, y_train)
    
    print("Evaluating model...")
    y_pred = svc.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {acc*100:.2f}%")
    
    print(f"Saving model to {model_path}...")
    pickle.dump(svc, open(model_path, 'wb'))
    print("Done!")

if __name__ == "__main__":
    retrain_model()


import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

def generate_synthetic(n=3000, random_state=42):
    rng = np.random.RandomState(random_state)
    age = rng.randint(1,90,size=n)
    systolic = rng.randint(90,160,size=n)
    heart_rate = rng.randint(50,140,size=n)
    oxygen = rng.randint(85,100,size=n)
    fever = np.round(rng.normal(37,1.5,size=n),1)
    cough = rng.binomial(1,0.3,size=n)
    breathless = rng.binomial(1,0.15,size=n)
    sore_throat = rng.binomial(1,0.2,size=n)
    fatigue = rng.binomial(1,0.25,size=n)
    # Labels: Healthy, Common Cold, Pneumonia, COVID-19 (synthetic rules)
    labels = []
    for i in range(n):
        if oxygen[i] < 92 or (fever[i]>38.5 and breathless[i]):
            labels.append('Pneumonia')
        elif fever[i]>38 and cough[i] and fatigue[i]:
            labels.append('COVID-19')
        elif cough[i] or sore_throat[i]:
            labels.append('Common Cold')
        else:
            labels.append('Healthy')
    df = pd.DataFrame(dict(
        age=age, systolic=systolic, heart_rate=heart_rate, oxygen=oxygen, fever=fever,
        cough=cough, breathless=breathless, sore_throat=sore_throat, fatigue=fatigue, label=labels
    ))
    return df

def train_and_save(path='model/model.pkl'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df = generate_synthetic()
    X = df.drop(columns=['label'])
    y = df['label']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42, stratify=y)
    clf = RandomForestClassifier(n_estimators=200, random_state=42)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    print('Accuracy:', accuracy_score(y_test, preds))
    print(classification_report(y_test, preds))
    joblib.dump(clf, path)
    print('Model saved to', path)

if __name__ == '__main__':
    train_and_save()

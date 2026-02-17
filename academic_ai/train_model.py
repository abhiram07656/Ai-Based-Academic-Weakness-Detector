import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = {
    'math': [30, 80, 40, 90, 50, 25, 60],
    'physics': [35, 85, 45, 95, 55, 30, 65],
    'chemistry': [40, 88, 50, 97, 60, 35, 70],
    'weak_subject': ['math', 'none', 'physics', 'none', 'math', 'math', 'none']
}

df = pd.DataFrame(data)

X = df[['math', 'physics', 'chemistry']]
y = df['weak_subject']

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained successfully!")

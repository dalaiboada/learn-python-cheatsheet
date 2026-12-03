#¡crea tu proyecto individual!

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv('train.csv')
#df_test = pd.read_csv('test.csv')

print("\nPrimeras 5 filas de datos")
print(df.head())

print("\nEstructura de las columnas y tipos de datos")
print(df.info())

""" 
has_mobile
id
relation
ocupation_name 
career_start
career_end
bdate
city

y: result
"""

def preparar(df):
    data = df.copy()
    
    # Eliminar columnas que no son necesarias para el análisis
    columnas = ['id', 'has_mobile', 'relation', 
                'ocupation_name', 
                'career_start', 
                'career_end', 
                'bdate', 'langs','has_photo', 'ocupation_name',
                'city', 'education_status', 'graduation', 'followers_count'
                ]
    
    data = data.drop(columns=columnas, errors='ignore')
    
    # Rellenar valores nulos
    data['education_form'] = data['education_form'].fillna('Full-time') # Full-time
    data['occupation_type'] = data['occupation_type'].fillna('university') # university
    
    data = pd.get_dummies(data, drop_first=True)
    
    return data

X = preparar(df.drop(columns=['result'], errors='ignore'))
y = df['result']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# escalar columnas
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print('Entrenando algoritmo')
knn = KNeighborsClassifier(n_neighbors=20, metric='manhattan')
knn.fit(X_train_scaled, y_train)

y_pred = knn.predict(X_test_scaled)

print('Algritmo entrenado, evaluando resultados')

accuracy = accuracy_score(y_test, y_pred)

print(accuracy)

print('Promedio de aciertos del modelo', accuracy)
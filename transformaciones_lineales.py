import numpy as np

# Definimos las funciones
def transform_vector(vector,transformation_matrix):
    return np.dot(transformation_matrix,vector)

print(''' El comando "np.dot()" toma un vector y una matriz de transformación
como entrada; y aplica la Transformación Lineal al vector.''')

# Definimos los vectores
vector_r2 = np.array([1,2])

transformation_matrix = np.array([
    [1,0],
    [0,1],
    [1,1]
])

# Ahora aplicamos la Transformación Lineal
transformed_vector_r3 = transform_vector(vector_r2,transformation_matrix)

# Impresiones en la pantalla de la terminal
print(vector_r2)
print(transformation_matrix)
print(transformed_vector_r3)

# En este código logro hacer una transformación de un vector en R2 a un vector en R3
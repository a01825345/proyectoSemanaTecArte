# Se importa la librería de pandas para poder leer el archivo.
import pandas as pd

# Se importan las funciones para calcular el área de cada figura.
from funciones import triangulo, rectangulo, circulo

# Se asigna el archivo (leído a través de pandas) a una variable.
data = pd.read_csv("figuras.csv")

# Mensaje de bienvenida.
print("Procesando figuras ... \n")

# Se crea un ciclo para evaluar cada fila del archivo.
for index, row in data.iterrows():
	# Según la figura se utilizará la función correspondiente.
        if row['FIGURA'] == "t":
                area = triangulo(row['MEDIDA1'], row['MEDIDA2'])
        elif row['FIGURA'] == "r":
                area = rectangulo(row['MEDIDA1'], row['MEDIDA2'])
        elif row['FIGURA'] == "c":
                area = circulo(row['MEDIDA1'])
	# Al final se imprime la información de la figura y el área calculada.
        print(f"Fila {index + 1}: Figura = {row['FIGURA']}, Medida1 = {row['MEDIDA1']}, Medida2 = {row['MEDIDA2']}, Area = {round(area,2)}")


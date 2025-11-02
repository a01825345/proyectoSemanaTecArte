# Se importa la librería de matemáticas para poder usar pi.
import math

# Función para calcular el área de un triángulo.
def triangulo(medida1, medida2):
        area = (medida1 * medida2) / 2
        return area

# Función para calcular el área de un rectángulo.
def rectangulo(medida1, medida2):
        area = medida1 * medida2
        return area

# Función para calcular el área de un círculo.
def circulo(medida1):
        area = math.pi * (medida1**2)
        return area



# Nivel 1: Clase Punto
# ● Crear archivo punto.py dentro de src
# ● Crear la clase Punto con dos atributos x e y (ambos numéricos), con el correspondiente constructor
# que recibe ambos valores.
# ● Definir métodos tales como:
# ○ eje_x, eje_y
# ○ impresion (devuelve en representación de string ambos valores)
# ○ opuesto (devuelve el punto opuesto)
# ○ Cualquier otro método que considere importante
from math import sqrt
class Punto():
    def __init__(self,eje_x,eje_y):
        if not isinstance(eje_x,(int,float)) or not isinstance(eje_y,(int,float)):
            raise ValueError("ingrese solo valores numericos")
        self.eje_x = eje_x
        self.eje_y = eje_y
    def get_eje_x(self):
        return self.eje_x
    def get_eje_y(self):
        return self.eje_y
    def set_eje_x(self,valor=int):
        self.eje_x = valor
    def set_eje_y(self,valor=int):
        self.eje_y = valor
    def impresion(self):
        return f"Coordenadas del Punto({self.get_eje_x()};{self.get_eje_y()})"
    def opuesto(self):
        return Punto(-self.get_eje_x(),-self.get_eje_y())
    def mover(self,a,b ):#muevo sumando a mis atributos originales
        self.eje_x += a
        self.eje_y += b

        
    def distancia_origen(self):#pensando como llegar a 0 los ejes
        return sqrt((self.get_eje_x()**2)+(self.get_eje_y()**2))


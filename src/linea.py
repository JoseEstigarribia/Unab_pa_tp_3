"""
Ejercicio 3:
Define una clase Línea con dos atributos: _punto_a y _punto_b. Son dos puntos por los que
pasa la línea en un espacio de dos dimensiones.
La clase dispondrá de los siguientes métodos:
● Linea(Punto, Punto) Constructor que recibe como parámetros dos objetos de la clase
Punto, que son utilizados para inicializar los atributos.
● mueve_derecha(float) Desplaza la línea a la derecha la distancia que se indique.
● mueve_izquierda(float) Desplaza la línea a la izquierda la distancia que se indique.
● mueve_arriba(float) Desplaza la línea hacia arriba la distancia que se indique.
● mueve_abajo(float) Desplaza la línea hacia abajo la distancia que se indique.

"""
from src.punto import Punto
class Linea():
    def __init__(self,punto_a,punto_b):
        self._punto_a =  punto_a
        self._punto_b =  punto_b
    def __str__(self):
        return f"Puntos de la Linea | Punto A : {self._punto_a.impresion()} ; Punto B : {self._punto_b.impresion()}"
    def derecha(self,distancia):
        xa = self._punto_a.get_eje_x() 
        xa += distancia
        xb = self._punto_b.get_eje_x() 
        xb += distancia
        self._punto_a.set_eje_x(xa)
        self._punto_b.set_eje_x(xb)
    def izquierda(self,distancia):
        xa = self._punto_a.get_eje_x() 
        xa -= distancia
        xb = self._punto_b.get_eje_x() 
        xb -= distancia
        self._punto_a.set_eje_x(xa)
        self._punto_b.set_eje_x(xb)
    def arriba(self,distancia):
        ya = self._punto_a.get_eje_y() 
        ya += distancia
        yb = self._punto_b.get_eje_y() 
        yb += distancia
        self._punto_a.set_eje_y(ya)
        self._punto_b.set_eje_y(yb)    
    def abajo(self,distancia):
        ya = self._punto_a.get_eje_y() 
        ya -= distancia
        yb = self._punto_b.get_eje_y() 
        yb -= distancia
        self._punto_a.set_eje_y(ya)
        self._punto_b.set_eje_y(yb) 

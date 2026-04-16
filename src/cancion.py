"""
Ejercicio 4:
Desarrolla una clase Cancion con los siguientes atributos:
● titulo: una variable String que guarda el título de la canción.
● autor: una variable String que guarda el autor de la canción.
Con los siguientes métodos:
● Cancion(String, String): constructor que recibe como parámetros el título y el autor de la
canción (por este orden).
● get_titulo(): devuelve el título de la canción.
● get_autor(): devuelve el autor de la canción.
● set_titulo(String): establece el título de la canción.
● set_autor(String): establece el autor de la canción

"""

class Cancion():
    def __init__(self,titulo,autor):
        if not isinstance(titulo,str) or not isinstance(autor,str):
            raise ValueError("Los valores deben ser Texto")
        self._titulo = titulo
        self._autor = autor
    def get_titulo(self):
        return self._titulo
    def get_autor(self):
        return self._autor 
    def set_titulo(self,dato):
        if not isinstance(dato,str):
            raise ValueError("El titulo debe ser Texto")
        self._titulo = dato
    def set_autor(self,dato):
        if not isinstance(dato,str):
            raise ValueError("El autor debe ser Texto")
        self._autor = dato        
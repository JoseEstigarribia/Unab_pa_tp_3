from src.punto import Punto
from src.linea import Linea

if __name__ == "__main__":
    p1 = Punto(3,4)
    print(p1.impresion())
    p2 = p1.opuesto()
    print(p2.distancia_origen())
    p2.mover(2,3)
    print(p2.distancia_origen())

    #test linea

    l1 = Linea(Punto(3,4),Punto(1,2))
    print(l1)
    l1.derecha(5)
    print(l1)
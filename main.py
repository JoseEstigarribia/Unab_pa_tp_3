from src.punto import Punto

if __name__ == "__main__":
    p1 = Punto(3,4)
    print(p1.impresion())
    p2 = p1.opuesto()
    print(p2.distancia_origen())
    p2.mover(2,3)
    print(p2.distancia_origen())


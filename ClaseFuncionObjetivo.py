
# importar la libreria re para analizar la cadena (FO)
import re
# importar la case previamente definida
from ClaseBinomio import BinomioParaAnalizar

class FuncionObjetivo:
    """
    Representa y permite evaluar la Función Objetivo de la Programación Lineal:
    F(x, y) = Ax + By + C
    
    Se basa en BinomioParaAnalizar para extraer los coeficientes A y B.
    Por simplicidad en este contexto, C (el término constante) se asume 0, 
    ya que no afecta la optimización (solo desplaza el resultado).
    """
    
    def __init__(self, cadena_funcion: str):
        # La función objetivo es una función lineal 
        # Creamos una instancia de BinomioParaAnalizar para extraer X e Y.
        # Esto simplifica el análisis de la cadena (ej: '40x + 50y').
        
        try:
            # Analiza el binomio de la función objetivo (ej: '40x + 50y')
            analizador = BinomioParaAnalizar(cadena_funcion)
            
            # asigno coeficientes
            self.__X = analizador.get_coeficiente_x()
            self.__Y = analizador.get_coeficiente_y()
            # Término constante (C) se establece en 0
            self.__Z = 0
            
            print(f"Función Objetivo creada: F(x,y) = {self.__X}x + {self.__Y}y + {self.__Z}")
            
        except ValueError as e:
            # lanza una excepcion si el formato de la cadena es incorrecto
            raise ValueError(f"Error al analizar la funcion objetivo: {e}.")
        
    def evaluar(self, x: float, y: float) -> float:
        """
        Evalúa la función objetivo F(x, y) = Ax + By + C en un punto dado (vértice).
        [cite: 34]
        
        Args:
            x (float): El valor de la variable x (ej: pantalones).
            y (float): El valor de la variable y (ej: remeras).
            
        Returns:
            float: El resultado de la evaluación.
        """
        # F(x,y) = Ax + By + C
        resultado = (self.__X * x) + (self.__Y * y) + self.__Z
        return resultado
    
    def get_coef_x(self) -> int:
        """Devuelve el coeficiente x"""
        return self.__X
    
    def get_coef_y(self) -> int:
        """Devuelve el coeficiente y"""
        return self.__Y
    
        
    
# # --- PRUEBA DE LA CLASE ---
# if __name__ == '__main__':
#     # Ejemplo del archivo 0001ejemplo01.txt: F(x,y) = 40x + 50y 
    
#     print("--- PRUEBA DE FUNCIÓN OBJETIVO ---")
    
#     try:
#         fo = FuncionObjetivo('40x + 50y')
        
#         # Vértice A (0, 30)
#         vertice_a = (0, 30)
#         resultado_a = fo.evaluar(vertice_a[0], vertice_a[1])
#         print(f"FO({vertice_a}) = {resultado_a} (Esperado: 1500)") # 40*0 + 50*30 = 1500 [cite: 34]

#         # Vértice F (20, 20)
#         vertice_f = (20, 20)
#         resultado_f = fo.evaluar(vertice_f[0], vertice_f[1])
#         print(f"FO({vertice_f}) = {resultado_f} (Esperado: 1800)") # 40*20 + 50*20 = 1800 [cite: 34]

#     except ValueError as e:
#         print(f"Ocurrió un error en la prueba: {e}")
    
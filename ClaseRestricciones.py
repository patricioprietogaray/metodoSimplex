import re
from ClaseBinomio import BinomioParaAnalizar # Importa la clase BinomioParaAnalizar

class RestriccionLineal:
    """
    Analiza y evalúa una restricción lineal de la forma: Ax + By [<= o >=] C.
    
    Attributes:
        __A (int): Coeficiente de X.
        __B (int): Coeficiente de Y.
        __C (float): El valor constante al lado derecho de la inecuación.
        __signo (str): El signo de la desigualdad ('<=' o '>=').
    """
    
    def __init__(self, cadena_restriccion: str):
        # Limpieza inicial
        cadena_limpia = cadena_restriccion.strip().replace(" ", "").lower()
        
        # 1. Identificar el signo de desigualdad y separar la cadena
        # Patrón: busca '<=' o '>='
        match_signo = re.search(r'(<=|>=)', cadena_limpia)
        
        if not match_signo:
             # Las restricciones son inecuaciones y deben tener un signo de desigualdad [cite: 27]
             raise ValueError(f"Restricción inválida: No se encontró el signo '<=' o '>=' en la restricción '{cadena_restriccion}'.")
        
        # Almacenar el signo encontrado
        self.__signo = match_signo.group(0) # Será '<=' o '>='
        
        # Separar la cadena en la expresión lineal (izquierda) y el límite (derecha)
        partes = re.split(r'(<=|>=)', cadena_limpia, 1)
        expresion_izquierda = partes[0]
        expresion_derecha = partes[2]
        
        # 2. Analizar la expresión lineal (izquierda)
        # Usamos BinomioParaAnalizar para extraer A y B (coeficientes de x e y)
        try:
            analizador = BinomioParaAnalizar(expresion_izquierda)
            self.__A = analizador.get_coeficiente_x()
            self.__B = analizador.get_coeficiente_y()
        except ValueError as e:
            raise ValueError(f"Error al analizar la parte lineal de la restricción ('{expresion_izquierda}'): {e}")
            
        # 3. Almacenar el valor límite C (derecha)
        try:
            self.__C = float(expresion_derecha)
        except ValueError:
            raise ValueError(f"El valor límite (C) debe ser un número. Recibido: '{expresion_derecha}'")

        print(f"Restricción analizada: {self.__A}x + {self.__B}y {self.__signo} {self.__C}")

    def evaluar_punto(self, x: float, y: float) -> bool:
        """
        Evalúa si un punto (x, y) cumple con la restricción (es factible).
        
        Args:
            x (float): Coordenada x del punto a verificar.
            y (float): Coordenada y del punto a verificar.
            
        Returns:
            bool: True si el punto cumple la inecuación, False en caso contrario.
        """
        # Calcular el valor de la parte izquierda: Ax + By
        valor_izquierda = (self.__A * x) + (self.__B * y)
        
        # Determinar si se cumple la inecuación
        if self.__signo == '<=':
            es_valido = valor_izquierda <= self.__C
        elif self.__signo == '>=':
            es_valido = valor_izquierda >= self.__C
        else:
            # Esto no debería ocurrir si el __init__ funciona correctamente
            es_valido = False
            
        # print(f"Evaluando ({x}, {y}) en {self.__A}x + {self.__B}y {self.__signo} {self.__C}: {valor_izquierda} {self.__signo} {self.__C} -> {es_valido}")
        return es_valido

    # Métodos getter
    def get_coef_a(self):
        return self.__A
    
    def get_coef_b(self):
        return self.__B
    
    def get_limite_c(self):
        return self.__C
    
    def get_signo(self):
        return self.__signo


# # --- PRUEBA DE LA CLASE ---
# if __name__ == '__main__':
#     # Restricciones del ejemplo de programación lineal [cite: 1]
#     r1_cadena = "x + 2y <= 60"
#     r2_cadena = "4x + 2y <= 120"
    
#     print("--- PRUEBAS DE RESTRICCIÓN LINEAL ---")
    
#     try:
#         r1 = RestriccionLineal(r1_cadena)
#         r2 = RestriccionLineal(r2_cadena)
#         r_no_neg_x = RestriccionLineal("x >= 0") # Restricción de no-negatividad [cite: 1]
        
#         # Punto de origen (0, 0) - Debe ser factible para r1 y r2 [cite: 12, 13]
#         print("\nEvaluando Origen (0, 0):")
#         print(f"r1 (0, 0): {r1.evaluar_punto(0, 0)} (Esperado: True)")
#         print(f"r2 (0, 0): {r2.evaluar_punto(0, 0)} (Esperado: True)")
        
#         # Vértice de intersección F (20, 20) - Debe ser factible [cite: 11]
#         print("\nEvaluando Intersección (20, 20):")
#         print(f"r1 (20, 20): {r1.evaluar_punto(20, 20)} (Esperado: True, 20 + 2*20 = 60)")
#         print(f"r2 (20, 20): {r2.evaluar_punto(20, 20)} (Esperado: True, 4*20 + 2*20 = 120)")
        
#         # Punto No Factible (Ej: 31, 0)
#         print("\nEvaluando Punto NO Factible (31, 0):")
#         print(f"r2 (31, 0): {r2.evaluar_punto(31, 0)} (Esperado: False, 4*31=124 > 120)")
        
#         # Prueba de restricción de no-negatividad (r3)
#         print(f"r3 (5, 5): {r_no_neg_x.evaluar_punto(5, 5)} (Esperado: True)")
#         print(f"r3 (-1, 5): {r_no_neg_x.evaluar_punto(-1, 5)} (Esperado: False)")
        
#     except ValueError as e:
#         print(f"\nOcurrió un error: {e}")
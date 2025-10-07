import re
from ClaseBinomio import BinomioParaAnalizar # Importa la clase BinomioParaAnalizar

class RestriccionLineal:
    """
    Analiza y evalúa una restricción lineal de la forma: Ax + By [<= o >=] C.
    
    Attributes:
        __X (int): Coeficiente de X.
        __Y (int): Coeficiente de Y.
        __Z (float): El valor constante al lado derecho de la inecuación.
        __signo (str): El signo de la desigualdad ('<=' o '>=').
    """
    
    def __init__(self, cadena_restriccion: str):
        # Limpieza inicial
        cadena_limpia = cadena_restriccion.strip().replace(" ", "").lower()
        
        # 1. Identificar el signo de desigualdad y separar la cadena
        # Patrón: busca '<=' o '>='
        match_signo = re.search(r'(<=|>=)', cadena_limpia)
        
        if not match_signo:
             # Las restricciones son inecuaciones y deben tener un signo de desigualdad 
             # para ser una restricción válida
             raise ValueError(f"Restricción inválida: No se encontró el signo '<=' o '>=' en la restricción '{cadena_restriccion}'.")
        
        # Almacenar el signo encontrado
        self.__signo = match_signo.group(0) # Será '<=' o '>='
        
        # Separar la cadena en la expresión lineal (izquierda) y el límite (derecha)
        partes = re.split(r'(<=|>=)', cadena_limpia, 1)
        expresion_izquierda = partes[0]
        expresion_derecha = partes[2]
        
        # 2. Analizar la expresión lineal (izquierda)
        # Usamos BinomioParaAnalizar para extraer los coeficientes X e Y
        try:
            analizador = BinomioParaAnalizar(expresion_izquierda)
            self.__X = analizador.get_coeficiente_x()
            self.__Y = analizador.get_coeficiente_y()
        except ValueError as e:
            raise ValueError(f"Error al analizar la parte lineal de la restricción ('{expresion_izquierda}'): {e}")
            
        # 3. Almacenar el valor límite Z (derecha)
        try:
            self.__Z = float(expresion_derecha)
        except ValueError:
            raise ValueError(f"El valor límite (Z) debe ser un número. Recibido: '{expresion_derecha}'")

        print(f"Restricción analizada: {self.__X}x + {self.__Y}y {self.__signo} {self.__Z}")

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
        valor_izquierda = (self.__X * x) + (self.__Y * y)
        
        # Determinar si se cumple la inecuación
        if self.__signo == '<=':
            es_valido = valor_izquierda <= self.__Z
        elif self.__signo == '>=':
            es_valido = valor_izquierda >= self.__Z
        else:
            # Fallback
            # Esto no debería ocurrir si el __init__ funciona correctamente
            es_valido = False
            
        # print(f"Evaluando ({x}, {y}) en {self.__A}x + {self.__B}y {self.__signo} {self.__C}: {valor_izquierda} {self.__signo} {self.__C} -> {es_valido}")
        return es_valido

    # Métodos getter
    def get_coef_x(self):
        """Devuelve el coeficiente X."""
        return self.__X
    
    def get_coef_y(self):
        """Devuelve el coeficiente Y."""
        return self.__Y
    
    def get_limite_z(self):
        """Devuelve el valor límite Z."""
        return self.__Z
    
    def get_signo(self):
        """Devuelve el signo de la inecuación ('<=' o '>=')."""
        return self.__signo



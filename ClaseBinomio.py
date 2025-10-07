import re

from ClaseMonomio import MonomioParaAnalizar

class BinomioParaAnalizar:
    """
    Analiza una cadena que representa un binomio de la forma ax + by (o desordenado)
    para extraer y almacenar los coeficientes 'a' y 'b' para las variables x e y.
    También puede manejar un monomio simple (ej: '5x' o '2y').
    """
    
    def __init__(self, binomio_cadena: str):
        # Limpiar espacios
        cadena_limpia = binomio_cadena.strip().replace(" ", "").lower()
        print(f"Analizando el binomio: {cadena_limpia}")
        
        self.__coeficiente_x = 0
        self.__coeficiente_y = 0
        
        # Separa la cadena en los términos individuales (monomios)
        terminos = self._separar_monomios(cadena_limpia)
        
        # Valida que la expresión contenga el número correcto de términos variables
        if len(terminos) < 1 or len(terminos) > 2:
            raise ValueError(f"El binomio debe contener uno o dos términos con variables x o y. Recibido: {binomio_cadena}")
            
        # Analizar cada término y asignar el coeficiente a la variable correspondiente
        for termino in terminos:
            # Usa la clase MonomioParaAnalizar para descomponer el término
            monomio = MonomioParaAnalizar(termino) 
            coef = monomio.get_coeficiente()
            var = monomio.get_variable()
            
            if var == 'x':
                self.__coeficiente_x = coef
            elif var == 'y':
                self.__coeficiente_y = coef
            
        # Verificación: asegurar que al menos haya una variable x o y
        if self.__coeficiente_x == 0 and self.__coeficiente_y == 0 and len(terminos) > 0:
             # Este error solo ocurre si los términos son monomios de grado cero (ej: '5+3')
             raise ValueError("El binomio/monomio debe contener al menos un término con variable 'x' o 'y'.")

    def _separar_monomios(self, cadena: str) -> list[str]:
        """
        Separa la cadena del binomio en una lista de monomios individuales.
        Busca el signo de suma o resta que NO esté al comienzo.
        """
        
        # Expresión regular que busca '+' o '-' que no estén al inicio de la cadena.            
        match_separador = re.search(r'(?<!^)[+-]', cadena)
        
        if match_separador:
        # Si se encuentra un separador interno, divide la cadena en dos términos
            if not match_separador.start() == 0:
                indice_separador = match_separador.start()
                print(f"indice_separador: {indice_separador}")
            
            termino1 = cadena[:indice_separador]
            termino2 = cadena[indice_separador:]
            print(f"termino 1: {termino1}")
            print(f"termino 2: {termino2}")
            
            # Quita un posible '+' inicial del primer término (ej: "+2x+3y" -> "2x")
            if termino1.startswith('+'):
                termino1 = termino1[1:]
                
            return [termino1, termino2]
        else:
            # Si no hay separador interno, es un monomio simple.
            # Se asegura de que contenga una variable y quita un posible '+' inicial.
            return [cadena.lstrip('+')] if cadena and re.search(r'[a-zA-Z]', cadena) else []

    def get_coeficiente_x(self) -> int:
        """Devuelve el coeficiente 'A' de la variable x."""
        return self.__coeficiente_x

    def get_coeficiente_y(self) -> int:
        """Devuelve el coeficiente 'B' de la variable y."""
        return self.__coeficiente_y


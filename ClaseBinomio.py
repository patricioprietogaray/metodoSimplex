import re

from ClaseMonomio import MonomioParaAnalizar

class BinomioParaAnalizar:
    """
    Analiza una cadena que representa un binomio de la forma ax + by (o desordenado).
    Almacena los coeficientes a y b para x e y.
    """
    def __init__(self, binomio_cadena: str):
        # Limpiar espacios
        cadena_limpia = binomio_cadena.strip().replace(" ", "").lower()
        print(f"Analizando el binomio: {cadena_limpia}")
        
        self.__coeficiente_x = 0
        self.__coeficiente_y = 0
        
        terminos = self._separar_monomios(cadena_limpia)
        
        if len(terminos) < 1 or len(terminos) > 2:
            raise ValueError(f"El binomio debe contener uno o dos términos con variables x o y. Recibido: {binomio_cadena}")
            
        # Analizar cada término y asignar el coeficiente
        for termino in terminos:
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
        # ... (método _separar_monomios sin cambios)
        # if cadena.startswith(tuple('0123456789a-z')):
            # cadena = "+" + cadena
            # print("Cadena: "+cadena)
            
            
            
            
        match_separador = re.search(r'(?<!^)[+-]', cadena)
        
        
        if match_separador:
            if not match_separador.start() == 0:
                indice_separador = match_separador.start()
                print(f"indice_separador: {indice_separador}")
            
            termino1 = cadena[:indice_separador]
            termino2 = cadena[indice_separador:]
            print(f"termino 1: {termino1}")
            print(f"termino 2: {termino2}")
            
            if termino1.startswith('+'):
                termino1 = termino1[1:]
                
            return [termino1, termino2]
        else:
            return [cadena.lstrip('+')] if cadena and re.search(r'[a-zA-Z]', cadena) else []

    def get_coeficiente_x(self) -> int:
        return self.__coeficiente_x

    def get_coeficiente_y(self) -> int:
        return self.__coeficiente_y

# # ... (Bloque if __name__ == '__main__': para pruebas)
# if __name__ == '__main__':
    
#     # Bloque de pruebas para la clase BinomioParaAnalizar
#     print("--- PRUEBAS DE BINOMIO ---")
#     try:
#         b1 = BinomioParaAnalizar('2x + 3y')
#         print(f"2x + 3y -> Coeficientes: X={b1.get_coeficiente_x()}, Y={b1.get_coeficiente_y()}") 

#         b2 = BinomioParaAnalizar('-y - 10x')
#         print(f"-y - 10x -> Coeficientes: X={b2.get_coeficiente_x()}, Y={b2.get_coeficiente_y()}") 

#         b3 = BinomioParaAnalizar('x-y')
#         print(f"x-y -> Coeficientes: X={b3.get_coeficiente_x()}, Y={b3.get_coeficiente_y()}") 

#         b4 = BinomioParaAnalizar('5x') # Monomio simple, ahora manejado
#         print(f"5x -> Coeficientes: X={b4.get_coeficiente_x()}, Y={b4.get_coeficiente_y()}") 

#         # Prueba de error (solo números)
#         # b5 = BinomioParaAnalizar('5+3') 
        
#     except ValueError as e:
#         print(f"Error: {e}")



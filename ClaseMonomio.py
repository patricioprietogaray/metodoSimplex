# un monomio se compone de un valor numerico y 
# una letra para un monomio de primer grado ej: 2x
# un monomio de grado cero solo el valor numerico ej: 5
# el numero puede ser positivo o negativo
# si el numero es igual a cero no se visualiza ni el numero ni su letra asignada


# ya esta el monomio correctamente formado


import re

class MonomioParaAnalizar:
    """
    Analiza una cadena que representa un monomio de primer grado (ej: '5x', '-y')
    o de grado cero (ej: '123') para extraer su coeficiente y su variable.
    """
    def __init__(self, cadena: str):
        # strip saca los espacios antes y despues de la cadena, '  a  d ' --> 'a  d'
        # replace elimina los espacios 'a  d' --> 'ad' que pueda tener en el medio 
        # Limpieza inicial: elimina espacios al inicio/fin y en el medio de la cadena.
        self.__cadena = cadena.strip().replace(" ", "")
        
        # Almacenar el coeficiente y la parte variable/grado
        # Es crucial que el self.__coeficiente almacene el valor devuelto
        self.__coeficiente, self.__variable = self._extraer_componentes(self.__cadena)
                

    def _extraer_componentes(self, termino: str) -> tuple[int, str]:
        """
        Busca y extrae el coeficiente (entero) y la variable (cadena) del término.
        
        Retorna una tupla: (coeficiente: int, variable: str)
        """
        
        # Convertir a minúsculas para análisis uniforme
        termino = termino.lower() 
        print(F"Analizando el monomio: {termino}")
        
        # Caso 1: Monomio de grado cero solo el número
        # Si todo el término es solo un numero, solo tenemos el coeficiente y
        # una variable vacia
        try: 
            # Coeficiente es el número, variable vacía.
            return int(termino), ""
        except ValueError:
            # Si falla, es porque hay una variable y es de primer grado.
            pass  
        
        
        # Caso 2: Monomio de Primer Grado

        # Buscar la letra (la variable)
        match_var = re.search(r'[a-zA-Z]', termino)
        # Captura la primera letra encontrada.
        variable = match_var.group(0) if match_var else ""

        # Extraer la parte del coeficiente (lo que está antes de la variable)
        # Elimina la variable de la cadena para aislar el coeficiente numérico.
        coef_str = termino.replace(variable, "",1)
        
        # Caso 3: Coeficientes implícitos -x  --> -1x
        if coef_str == "" or coef_str == "+":
            # retorno la variable positiva
            # Si no hay número o solo hay un '+', el coeficiente es +1.
            return 1, variable
        
        if coef_str == "-":
            # Si solo hay un '-', el coeficiente es -1.
            return -1, variable
        
        # Caso de coeficiente explícito
        try:
            # Convierte la cadena del coeficiente a entero.
            return int(coef_str), variable
        except ValueError:
             # Si hay un error (ej: '5xx' o valor no numérico), retorna 0.
            return 0, variable
    
    def get_coeficiente(self):
        """Devuelve el coeficiente numérico del monomio."""
        return self.__coeficiente
    
    def get_variable(self):
        """Devuelve la variable del monomio (ej: 'x', 'y' o '')."""
        return self.__variable
        

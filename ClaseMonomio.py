# un monomio se compone de un valor numerico y una letra para un monomio de primer grado ej: 2x
# un monomio de grado cero solo el valor numerico ej: 5
# el numero puede ser positivo o negativo
# si el numero es igual a cero no se visualiza ni el numero ni su letra asignada


# ya esta el monomio correctamente formado


import re

class MonomioParaAnalizar:
    def __init__(self, cadena: str):
        # strip saca los espacios antes y despues de la cadena, '  a  d ' --> 'a  d'
        # replace elimina los espacios 'a  d' --> 'ad' que pueda tener en el medio 
        self.__cadena = cadena.strip().replace(" ", "")
        
        # print(f"Cadena a extraer: {self.__cadena}")
        
        # Almacenar el coeficiente y la parte variable/grado
        # Es crucial que el self.__coeficiente almacene el valor devuelto
        self.__coeficiente, self.__variable = self._extraer_componentes(self.__cadena)
        #     -> tuple[int, str]:
        
        # self._extraer_componentes(self.__cadena)
        

    def _extraer_componentes(self, termino: str) -> tuple[int, str]:
        """
        Busca y extrae el coeficiente (entero) y la variable (cadena) del término.
        
        Retorna una tupla: (coeficiente: int, variable: str)
        """
        
        # paso a minusculas el término
        termino = termino.lower() 
        print(F"Analizando el monomio: {termino}")
        
        # Caso 1: Monomio de grado cero solo el número
        # Si todo el término es solo un numero, solo tenemos el coeficiente y
        # una variable vacia
        try: 
            return int(termino), ""
        except ValueError:
            pass  #Si falla es porque hay un coeficiente y variable
        
        
        # Caso 2: Monomio de Primer Grado

        # Buscar la letra (la variable)
        match_var = re.search(r'[a-zA-Z]', termino)
        variable = match_var.group(0) if match_var else ""

        # Extraer la parte del coeficiente (lo que está antes de la variable)
        coef_str = termino.replace(variable, "",1)
        # print(f"Término solo coeficiente: {coef_str}")
        
        # Caso 3: Coeficientes implícitos -x  --> -1x
        if coef_str == "" or coef_str == "+":
            # retorno la variable positiva
            return 1, variable
        
        if coef_str == "-":
            return -1, variable
        
        # Caso de coeficiente explícito
        try:
            return int(coef_str), variable
        except ValueError:
            # si hay algún error ej: 5xx u otro valor extraño
            return 0, variable
    
    def get_coeficiente(self):
        return self.__coeficiente
    
    def get_variable(self):
        return self.__variable
        
# # terminal
# # Prueba directa del constructor

# mpa1 = MonomioParaAnalizar('-5x')
# print(f"Monomio para analizar: -5x ---> Coef: {mpa1.get_coeficiente()}, Var: '{mpa1.get_variable()}'.")

# mpa2 = MonomioParaAnalizar('  -    x')
# print(f"Monomio para analizar sin coeficiente: -x ---> Coef: {mpa2.get_coeficiente()}, Var: '{mpa2.get_variable()}'.")

# mpa3 = MonomioParaAnalizar('123')
# print(f"Monomio para analizar grado cero: 123 ---> Coef: {mpa3.get_coeficiente()}, Var: '{mpa3.get_variable()}'.")

# mpa4 = MonomioParaAnalizar('y')
# print(f"Monomio para analizar coeficiente +1: y ---> Coef: {mpa4.get_coeficiente()}, Var: '{mpa4.get_variable()}'.")


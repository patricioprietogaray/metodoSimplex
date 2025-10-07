# Main.py

from ClaseFuncionObjetivo import FuncionObjetivo
from ClaseRestricciones import RestriccionLineal
import math 

# =================================================================
# CLASE SOLVER: ProblemaPL
# Aplica el Método de los Vértices para Programación Lineal 2D.
# =================================================================

class ProblemaPL:
    """
    Gestiona y resuelve un problema de Programación Lineal 
    en dos variables (x, y) usando el Método de los Vértices.
    """
    def __init__(self, funcion_objetivo: FuncionObjetivo, restricciones: list[RestriccionLineal], tipo_optimizacion: str):
        """
        Inicializa el problema de PL.
        
        Args:
            funcion_objetivo (FuncionObjetivo): La función a maximizar/minimizar.
            restricciones (list[RestriccionLineal]): Lista de inecuaciones.
            tipo_optimizacion (str): 'Maximizar' o 'Minimizar'.
        """
        self.fo = funcion_objetivo
        self.restricciones = restricciones
        self.tipo_optimizacion = tipo_optimizacion.lower()
        self.vertices_candidatos = []
        self.vertices_factibles = []
        self.solucion_optima = None

    def _resolver_sistema_2x2(self, r1: RestriccionLineal, r2: RestriccionLineal) -> tuple[float, float] | None:
        """
        Resuelve un sistema de 2x2 ecuaciones lineales (A1*x + B1*y = C1, A2*x + B2*y = C2)
        para encontrar el punto de intersección (vértice), usando la regla de Cramer.
        
        Nota: Se accede a los atributos privados de RestriccionLineal por convención 
        en un entorno de proyecto controlado, usando la convención de Python: _Clase__atributo.
        """
        A1, B1, C1 = r1._RestriccionLineal__A, r1._RestriccionLineal__B, r1._RestriccionLineal__C
        A2, B2, C2 = r2._RestriccionLineal__A, r2._RestriccionLineal__B, r2._RestriccionLineal__C

        # Determinante principal D = A1*B2 - A2*B1
        D = A1 * B2 - A2 * B1
        
        # Si D es 0, las rectas son paralelas o coincidentes
        if abs(D) < 1e-9: # Usamos un umbral para comparar flotantes con cero
            return None 
        
        # Determinantes para x y y
        Dx = C1 * B2 - C2 * B1
        Dy = A1 * C2 - A2 * C1
        
        x = Dx / D
        y = Dy / D
        
        return x, y
    
    def _encontrar_vertices_candidatos(self):
        """
        Identifica todos los posibles vértices (puntos de corte) del sistema.
        """
        num_restricciones = len(self.restricciones)
        
        # Itera sobre todos los pares posibles de restricciones para encontrar sus intersecciones
        for i in range(num_restricciones):
            for j in range(i, num_restricciones):
                if i == j: continue

                r1 = self.restricciones[i]
                r2 = self.restricciones[j]
                
                vertice = self._resolver_sistema_2x2(r1, r2)
                
                # Almacena solo si se encontró una intersección única y no está ya en la lista
                if vertice and vertice not in self.vertices_candidatos:
                    self.vertices_candidatos.append(vertice)

    def _verificar_factibilidad(self):
        """
        Filtra los vértices candidatos para quedarse solo con los factibles,
        es decir, aquellos que cumplen TODAS las restricciones.
        """        
        for x, y in self.vertices_candidatos:
            # Asegurar que los puntos están en la región positiva
            if x < -1e-9 or y < -1e-9:
                continue

            es_factible = True
            for i, restriccion in enumerate(self.restricciones):
                if not restriccion.evaluar_punto(x, y):
                    es_factible = False
                    break
            
            if es_factible:
                # Agrega solo los vértices factibles
                self.vertices_factibles.append((x, y))

    def resolver(self) -> tuple[float, float, float] | None:
        """
        Ejecuta el proceso de resolución y encuentra el óptimo.
        
        Returns:
            (x_optimo, y_optimo, valor_optimo) o None si no hay solución.
        """
        print(f"\n--- INICIANDO SOLUCIÓN DE PROGRAMACIÓN LINEAL ({self.tipo_optimizacion.upper()}) ---")
        
        # 1. Encontrar vértices candidatos
        self._encontrar_vertices_candidatos()
        
        # 2. Agregar el origen (0, 0) y los cortes con los ejes, si son candidatos
        self.vertices_candidatos.extend([(0, 0)])

        # 3. Filtrar vértices factibles
        self._verificar_factibilidad()
        
        print(f"Vértices candidatos (incl. ejes): {len(self.vertices_candidatos)}")
        print(f"Vértices FACTIBLES (Región Factible): {len(self.vertices_factibles)}")
        
        if not self.vertices_factibles:
            print("ERROR: No se encontró una región factible. El problema no tiene solución.")
            return None
        
        # 4. Evaluar y optimizar
        resultados = {}
        for x, y in set(self.vertices_factibles): # Usamos set para eliminar duplicados
            valor_z = self.fo.evaluar(x, y)
            resultados[(x, y)] = valor_z
            print(f"Evaluando FO({x:.2f}, {y:.2f}) = {valor_z:.2f}")

        # Encontrar la solución óptima
        if self.tipo_optimizacion == 'maximizar':
            mejor_vertice, valor_optimo = max(resultados.items(), key=lambda item: item[1])
        elif self.tipo_optimizacion == 'minimizar':
            mejor_vertice, valor_optimo = min(resultados.items(), key=lambda item: item[1])
        else:
            raise ValueError("Tipo de optimización no válido. Use 'Maximizar' o 'Minimizar'.")
        
        x_optimo, y_optimo = mejor_vertice
        self.solucion_optima = (x_optimo, y_optimo, valor_optimo)
        
        return self.solucion_optima

# =================================================================
# BLOQUE PRINCIPAL DE EJECUCIÓN (MAIN)
# Resuelve el ejercicio de 0001ejemplo01.txt
# =================================================================

if __name__ == '__main__':
    
    # 1. Función Objetivo: Maximizar F(x,y) = 40x + 50y
    try:
        fo = FuncionObjetivo("40x + 50y")
        tipo_opt = "Maximizar"
    except Exception as e:
        print(f"ERROR al crear FuncionObjetivo: {e}")
        exit()

    print("\n--- CARGANDO RESTRICCIONES ---")
    # 2. Restricciones del problema
    restricciones_cadenas = [
        "x + 2y <= 60",
        "4x + 2y <= 120",
        "x >= 0",  # No-negatividad X
        "y >= 0"   # No-negatividad Y
    ]
    
    restricciones = []
    try:
        for cadena in restricciones_cadenas:
            restricciones.append(RestriccionLineal(cadena))
            print(f"Restricción cargada: {cadena}")
    except Exception as e:
        print(f"ERROR al cargar Restricción: {e}")
        exit()
        
    # 3. Solucionar el Problema de Programación Lineal (PL)
    solver = ProblemaPL(fo, restricciones, tipo_opt)
    solucion = solver.resolver()
    
    # 4. Mostrar el resultado
    if solucion:
        x_opt, y_opt, valor_opt = solucion
        print("\n=======================================================")
        print(f"SOLUCIÓN ÓPTIMA DEL PROBLEMA: {tipo_opt.upper()}")
        print(f"Producir (x, y) = ({x_opt:.2f}, {y_opt:.2f})")
        print(f"Ganancia/Valor Óptimo F(x, y) = {valor_opt:.2f}")
        print("=======================================================")
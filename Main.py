from ClaseFuncionObjetivo import FuncionObjetivo
from ClaseRestricciones import RestriccionLineal
from ClaseProblemaPL import ProblemaPL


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
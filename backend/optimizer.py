from typing import List, Tuple, Dict

def knapsack(capacidad: int, objetos: List[Dict[str, int | str]]) -> Tuple[List[str], int, int]:
    """
    0/1 Knapsack usando Programación Dinámica.
    - capacidad: presupuesto máximo (int >= 0)
    - objetos: lista de dicts con keys 'nombre', 'peso', 'ganancia'
    Devuelve (seleccionados, ganancia_total, peso_total)
    """
    n = len(objetos)
    # dp[i][w] = ganancia máxima usando los primeros i objetos y capacidad w
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    # Construcción de tabla
    for i in range(1, n + 1):
        peso = int(objetos[i-1]["peso"])
        gan = int(objetos[i-1]["ganancia"])
        for w in range(capacidad + 1):
            # Opción 1: no tomar el objeto i-1
            dp[i][w] = dp[i-1][w]
            # Opción 2: tomar el objeto i-1 si cabe
            if peso <= w:
                valor = dp[i-1][w - peso] + gan
                if valor > dp[i][w]:
                    dp[i][w] = valor

    # Reconstrucción de solución
    seleccionados_idx = []
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            seleccionados_idx.append(i-1)
            w -= int(objetos[i-1]["peso"])
    seleccionados_idx.reverse()

    seleccionados = [str(objetos[i]["nombre"]) for i in seleccionados_idx]
    ganancia_total = sum(int(objetos[i]["ganancia"]) for i in seleccionados_idx)
    peso_total = sum(int(objetos[i]["peso"]) for i in seleccionados_idx)
    return seleccionados, ganancia_total, peso_total

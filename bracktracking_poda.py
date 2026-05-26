from limpieza_data import clientes, distancias
from algoritmo_voraz import obtener_distancia

def ejecutar_backtracking(muestra, distancia_voraz):
    clientes_bt        = clientes.head(muestra).reset_index(drop=True)
    mejor              = {"distancia": distancia_voraz, "ruta": []}

    def buscar(barrio_actual, visitados, distancia_acum, ruta_actual):
        if distancia_acum >= mejor["distancia"]:
            return
        if len(visitados) == len(clientes_bt):
            mejor["distancia"] = distancia_acum
            mejor["ruta"]      = ruta_actual.copy()
            return
        for i, cli in clientes_bt.iterrows():
            if i not in visitados:
                d = obtener_distancia(barrio_actual, cli["id_barrio"])
                if d is None:
                    continue
                visitados.add(i)
                ruta_actual.append({"id": cli["id_cliente"],
                                    "nombre": cli["nombre_cliente"],
                                    "barrio": cli["barrio"]})
                buscar(cli["id_barrio"], visitados, distancia_acum + d, ruta_actual)
                visitados.remove(i)
                ruta_actual.pop()

    cliente_ini = clientes_bt.iloc[0]
    dist0       = obtener_distancia("B10", cliente_ini["id_barrio"])
    if dist0 is None:
        return None, []

    buscar(
        cliente_ini["id_barrio"],
        {0},
        dist0,
        [{"id": cliente_ini["id_cliente"],
          "nombre": cliente_ini["nombre_cliente"],
          "barrio": cliente_ini["barrio"]}]
    )

    return mejor["distancia"], mejor["ruta"]

if __name__ == "__main__":
    from algoritmo_voraz import ejecutar_voraz
    dist_voraz, _ = ejecutar_voraz(7)
    distancia, ruta = ejecutar_backtracking(7, dist_voraz)
    print("\nMEJOR RUTA (backtracking):")
    print("Depósito (B10)", end="")
    for paso in ruta:
        print(f" → {paso['id']} [{paso['barrio']}]", end="")
    print(f"\nDistancia total: {distancia:.1f} km")

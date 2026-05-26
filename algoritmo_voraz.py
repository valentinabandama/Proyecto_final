from limpieza_data import clientes, distancias

def obtener_distancia(origen, destino):
    fila = distancias[
        (distancias["origen"] == origen) &
        (distancias["destino"] == destino)
    ]
    if fila.empty:
        fila = distancias[
            (distancias["origen"] == destino) &
            (distancias["destino"] == origen)
        ]
    return fila.iloc[0]["distancia_km"] if not fila.empty else None

def ejecutar_voraz(muestra):
    clientes_voraz  = clientes.head(muestra).reset_index(drop=True)
    visitados       = []
    ruta            = []
    distancia_total = 0

    primer = clientes_voraz.iloc[0]
    dist0  = obtener_distancia("B10", primer["id_barrio"])
    if dist0 is not None:
        distancia_total += dist0

    visitados.append(primer["id_barrio"])
    ruta.append({"id": primer["id_cliente"],
                 "nombre": primer["nombre_cliente"],
                 "barrio": primer["barrio"]})
    barrio_actual = primer["id_barrio"]

    while len(visitados) < len(clientes_voraz["id_barrio"].unique()):
        mejor   = None
        menor_d = float("inf")

        for _, cli in clientes_voraz.iterrows():
            if cli["id_barrio"] in visitados:
                continue
            d = obtener_distancia(barrio_actual, cli["id_barrio"])
            if d is not None and d < menor_d:
                menor_d = d
                mejor   = cli

        if mejor is not None:
            barrio_actual = mejor["id_barrio"]
            visitados.append(barrio_actual)
            distancia_total += menor_d
            ruta.append({"id": mejor["id_cliente"],
                         "nombre": mejor["nombre_cliente"],
                         "barrio": mejor["barrio"]})

    return distancia_total, ruta

if __name__ == "__main__":
    distancia, ruta = ejecutar_voraz(7)
    print("\nRUTA VORAZ FINAL")
    print("Depósito (B10)", end="")
    for paso in ruta:
        print(f" → {paso['id']} [{paso['barrio']}]", end="")
    print(f"\nDistancia total: {distancia:.1f} km")
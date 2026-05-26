from limpieza_data import clientes, distancias

def construir_lista_clientes():
    lista = []
    for _, cliente in clientes.iterrows():
        fila = distancias[
            (distancias["origen"] == "B10") &
            (distancias["destino"] == cliente["id_barrio"])
        ]
        if not fila.empty:
            lista.append({
                "id_cliente":   cliente["id_cliente"],
                "nombre":       cliente["nombre_cliente"],
                "barrio":       cliente["barrio"],
                "distancia_km": fila.iloc[0]["distancia_km"]
            })
    return lista

def merge(izquierda, derecha):
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i]["distancia_km"] <= derecha[j]["distancia_km"]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado

def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    mitad = len(lista) // 2
    izq = merge_sort(lista[:mitad])
    der = merge_sort(lista[mitad:])
    return merge(izq, der)

if __name__ == "__main__":
    lista = construir_lista_clientes()
    ordenados = merge_sort(lista)
    print("\nCLIENTES ORDENADOS POR DISTANCIA\n")
    for c in ordenados:
        print(f"Cliente: {c['id_cliente']} | Barrio: {c['barrio']} | Distancia: {c['distancia_km']} km")
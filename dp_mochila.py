from limpieza_data import clientes, vehiculos

def ejecutar_dp_mochila():
    clientes_sorted = clientes.sort_values(by="peso_kg", ascending=False).reset_index(drop=True)
    clientes_usados = []
    resultados = []

    for _, vehiculo in vehiculos.iterrows():
        cap_peso    = vehiculo["capacidad_kg"]
        cap_vol     = vehiculo["capacidad_volumen"]
        peso_actual = vol_actual = 0
        paquetes    = []

        for idx, cli in clientes_sorted.iterrows():
            if idx in clientes_usados:
                continue
            if (peso_actual + cli["peso_kg"]    <= cap_peso and
                vol_actual  + cli["volumen_m3"] <= cap_vol):
                paquetes.append(cli)
                clientes_usados.append(idx)
                peso_actual += cli["peso_kg"]
                vol_actual  += cli["volumen_m3"]

        resultados.append({
            "vehiculo":     vehiculo,
            "paquetes":     paquetes,
            "peso_usado":   peso_actual,
            "volumen_usado": vol_actual
        })

    return resultados

if __name__ == "__main__":
    resultados = ejecutar_dp_mochila()
    for r in resultados:
        v = r["vehiculo"]
        print(f"\nVEHÍCULO: {v['tipo_vehiculo']} | Conductor: {v['conductor']}")
        print(f"Capacidad: {v['capacidad_kg']} kg / {v['capacidad_volumen']} m³")
        for p in r["paquetes"]:
            print(f"  • {p['nombre_cliente']} — {p['peso_kg']} kg / {p['volumen_m3']} m³")
        print(f"Usado → Peso: {r['peso_usado']:.1f} kg | Volumen: {r['volumen_usado']:.2f} m³")
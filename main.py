from limpieza_data import clientes, vehiculos, distancias
from marge_sort import construir_lista_clientes, merge_sort
from dp_mochila import ejecutar_dp_mochila
from algoritmo_voraz import ejecutar_voraz
from bracktracking_poda import ejecutar_backtracking

def separador(titulo):
    print("\n" + "=" * 60)
    print(f"  {titulo}")
    print("=" * 60)

# MÓDULO 1 — DIVIDE Y VENCERÁS: MERGE SORT
def mostrar_merge_sort():
    separador("MÓDULO 1 │ DIVIDE Y VENCERÁS — MERGE SORT")
    print("  Ordenando clientes por distancia desde depósito (B10)...")
    print("  Complejidad: O(n log n)\n")

    lista     = construir_lista_clientes()
    ordenados = merge_sort(lista)

    print(f"  {'CLIENTE':<8} {'NOMBRE':<22} {'BARRIO':<12} {'DISTANCIA':>10}")
    print(f"  {'-'*8} {'-'*22} {'-'*12} {'-'*10}")
    for c in ordenados:
        print(f"  {c['id_cliente']:<8} {c['nombre']:<22} {c['barrio']:<12} {c['distancia_km']:>9.1f} km")
    print(f"\n  Total clientes procesados: {len(ordenados)}")

# MÓDULO 2 — PROGRAMACIÓN DINÁMICA: MOCHILA
def mostrar_dp_mochila():
    separador("MÓDULO 2 │ PROGRAMACIÓN DINÁMICA — MOCHILA 0/1")
    print("  Asignando paquetes a vehículos por capacidad...")
    print("  Complejidad: O(n × capacidad)\n")

    resultados = ejecutar_dp_mochila()

    for r in resultados:
        v = r["vehiculo"]
        print(f" Vehículo: {v['id_vehiculo']} — {v['tipo_vehiculo']}")
        print(f" Conductor : {v['conductor']}")
        print(f" Capacidad : {v['capacidad_kg']} kg / {v['capacidad_volumen']} m³")
        if r["paquetes"]:
            print(f"     {'CLIENTE':<8} {'NOMBRE':<22} {'PESO':>8} {'VOLUMEN':>9}")
            print(f"     {'-'*8} {'-'*22} {'-'*8} {'-'*9}")
            for p in r["paquetes"]:
                print(f"     {p['id_cliente']:<8} {p['nombre_cliente']:<22} "
                      f"{p['peso_kg']:>7.1f}kg {p['volumen_m3']:>8.2f}m³")
            print(f"\n     Usado → Peso: {r['peso_usado']:.1f}/{v['capacidad_kg']} kg  "
                  f"│  Volumen: {r['volumen_usado']:.2f}/{v['capacidad_volumen']} m³")
            print(f"     Paquetes asignados: {len(r['paquetes'])}\n")
        else:
            print("Sin paquetes asignados.\n")

# MÓDULO 3 — ALGORITMO VORAZ
def mostrar_voraz(muestra):
    separador("MÓDULO 3 │ ALGORITMO VORAZ — VECINO MÁS CERCANO")
    print(f"  Construyendo ruta inicial greedy (N={muestra} clientes)...")
    print("  Complejidad: O(n²)\n")

    distancia, ruta = ejecutar_voraz(muestra)

    print("  RUTA VORAZ:")
    print("  Depósito (B10)", end="")
    for paso in ruta:
        print(f" → {paso['id']} [{paso['barrio']}]", end="")
    print(f"\n\n  Distancia total voraz: {distancia:.1f} km")
    return distancia

# MÓDULO 4 — BACKTRACKING CON PODA
def mostrar_backtracking(muestra, dist_voraz):
    separador("MÓDULO 4 │ BACKTRACKING CON PODA")
    print(f"  Explorando rutas exactas (N={muestra} clientes)...")
    print(f"  Límite superior inicial (voraz): {dist_voraz:.1f} km")
    print("  Complejidad: O(n!) con poda — reducción significativa\n")

    distancia, ruta = ejecutar_backtracking(muestra, dist_voraz)

    if ruta:
        print("  RUTA ÓPTIMA (backtracking):")
        print("  Depósito (B10)", end="")
        for paso in ruta:
            print(f" → {paso['id']} [{paso['barrio']}]", end="")
        print(f"\n\n  Distancia total óptima: {distancia:.1f} km")
    else:
        print("  ⚠ No se encontró ruta válida.")
    return distancia

# COMPARATIVA FINAL
def mostrar_comparativa(dist_voraz, dist_bt, muestra):
    separador("COMPARATIVA DE RESULTADOS")
    print(f"  Instancia: {muestra} clientes desde depósito B10\n")
    print(f"  {'Técnica':<30} {'Distancia':>12}  {'Complejidad'}")
    print(f"  {'-'*30} {'-'*12}  {'-'*20}")
    print(f"  {'Voraz (vecino más cercano)':<30} {dist_voraz:>10.1f} km  O(n²)")
    if dist_bt is not None:
        mejora = ((dist_voraz - dist_bt) / dist_voraz * 100) if dist_voraz > 0 else 0
        print(f"  {'Backtracking con poda':<30} {dist_bt:>10.1f} km  O(n!) podado")
        print(f"\n  Mejora obtenida con backtracking: {mejora:.1f}%")
    print()

# PUNTO DE ENTRADA
if __name__ == "__main__":
    print("\n" + "-" * 60)
    print("  OPTIRUTA+ │ SISTEMA DE OPTIMIZACIÓN DE RUTAS")
    print("  Ciudad: Ibagué │ Depósito central: B10 (Centro)")
    print("-" * 60)

    MUESTRA_N = 7

    mostrar_merge_sort()
    mostrar_dp_mochila()
    dist_voraz = mostrar_voraz(MUESTRA_N)
    dist_bt    = mostrar_backtracking(MUESTRA_N, dist_voraz)
    mostrar_comparativa(dist_voraz, dist_bt, MUESTRA_N)

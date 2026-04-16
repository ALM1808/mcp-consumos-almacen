from openpyxl import load_workbook


def cargar_registros():
    ruta_excel = "data/ABCCONSUMOS.xlsx"
    nombre_hoja = "ABC consumos de Almacén"

    wb = load_workbook(ruta_excel, data_only=True)
    ws = wb[nombre_hoja]

    registros = []
    grupo_actual = None

    for fila in ws.iter_rows(values_only=True):
        valor_columna_1 = fila[0]

        if valor_columna_1 is None:
            continue

        texto = str(valor_columna_1).strip()

        if texto.startswith("GRUPO:"):
            grupo_actual = texto.replace("GRUPO:", "").strip()
            continue

        codigo = fila[0]
        descripcion = fila[3]
        p_medio = fila[8]
        n_movimientos = fila[10]

        codigo_texto = str(codigo).strip()

        if not codigo_texto.isdigit():
            continue

        registro = {
            "grupo": grupo_actual,
            "codigo": codigo_texto,
            "descripcion": descripcion,
            "p_medio": p_medio,
            "n_movimientos": n_movimientos
        }

        registros.append(registro)

    return registros


def contar_registros():
    registros = cargar_registros()
    return len(registros)


def top_por_movimientos(n=5):
    registros = cargar_registros()

    registros_ordenados = sorted(
        registros,
        key=lambda x: x["n_movimientos"] if x["n_movimientos"] is not None else 0,
        reverse=True
    )

    return registros_ordenados[:n]


def listar_grupos():
    ruta_excel = "data/ABCCONSUMOS.xlsx"
    nombre_hoja = "ABC consumos de Almacén"

    wb = load_workbook(ruta_excel, data_only=True)
    ws = wb[nombre_hoja]

    grupos = []

    for fila in ws.iter_rows(values_only=True):
        valor = fila[0]

        if valor is None:
            continue

        texto = str(valor).strip()

        if texto.startswith("GRUPO:"):
            grupos.append(texto.replace("GRUPO:", "").strip())

    return grupos


def filtrar_por_grupo(grupo):
    registros = cargar_registros()
    return [r for r in registros if r["grupo"] == grupo]


def ejecutar_tool(nombre_tool, args):
    if nombre_tool == "contar_registros":
        return contar_registros()

    elif nombre_tool == "listar_grupos":
        return listar_grupos()

    elif nombre_tool == "top_por_movimientos":
        n = args.get("n", 5)
        return top_por_movimientos(n)

    elif nombre_tool == "filtrar_por_grupo":
        grupo = args.get("grupo")
        return filtrar_por_grupo(grupo)

    else:
        return "Tool no reconocida"


# SIMULACIÓN MCP

if __name__ == "__main__":
    print("Simulación MCP:\n")

    print("Tool: contar_registros")
    print(ejecutar_tool("contar_registros", {}))

    print("\nTool: listar_grupos")
    print(ejecutar_tool("listar_grupos", {}))

    print("\nTool: top_por_movimientos")
    for r in ejecutar_tool("top_por_movimientos", {"n": 3}):
        print(r)

    print("\nTool: filtrar_por_grupo (00)")
    for r in ejecutar_tool("filtrar_por_grupo", {"grupo": "00"})[:3]:
        print(r)
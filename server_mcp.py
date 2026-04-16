from openpyxl import load_workbook
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("consumos_almacen")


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
            "n_movimientos": n_movimientos,
        }

        registros.append(registro)

    return registros


@mcp.tool()
def contar_registros() -> int:
    """Devuelve el número total de artículos del Excel."""
    return len(cargar_registros())


@mcp.tool()
def listar_grupos() -> list[str]:
    """Devuelve la lista de grupos disponibles en el Excel."""
    registros = cargar_registros()
    grupos = sorted({r["grupo"] for r in registros if r["grupo"] is not None})
    return grupos


@mcp.tool()
def top_por_movimientos(n: int = 5) -> list[dict]:
    """Devuelve los artículos con más movimientos."""
    registros = cargar_registros()
    registros_ordenados = sorted(
        registros,
        key=lambda x: x["n_movimientos"] if x["n_movimientos"] is not None else 0,
        reverse=True,
    )
    return registros_ordenados[:n]


@mcp.tool()
def filtrar_por_grupo(grupo: str) -> list[dict]:
    """Devuelve los artículos de un grupo concreto."""
    registros = cargar_registros()
    return [r for r in registros if r["grupo"] == grupo]


if __name__ == "__main__":
    mcp.run()
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    command="python",
    args=["server_mcp.py"],
)


def extraer_resultado(respuesta):
    return respuesta.structuredContent["result"]


async def main():
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            print("Herramientas disponibles:")
            tools = await session.list_tools()
            for tool in tools.tools:
                print("-", tool.name)

            print("\nProbando contar_registros...")
            resultado = await session.call_tool("contar_registros", {})
            print(extraer_resultado(resultado))

            print("\nProbando listar_grupos...")
            resultado = await session.call_tool("listar_grupos", {})
            print(extraer_resultado(resultado))

            print("\nProbando top_por_movimientos...")
            resultado = await session.call_tool("top_por_movimientos", {"n": 3})
            for item in extraer_resultado(resultado):
                print(item)

            print("\nProbando filtrar_por_grupo...")
            resultado = await session.call_tool("filtrar_por_grupo", {"grupo": "00"})
            for item in extraer_resultado(resultado)[:5]:
                print(item)


if __name__ == "__main__":
    asyncio.run(main())
import os
from pathlib import Path
from uuid import uuid4
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Code Studio",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000"))
)

PASTA = Path("workspace").resolve()
PASTA.mkdir(exist_ok=True)

CHAVE = os.environ["STUDIO_KEY"]


@mcp.tool()
def status() -> str:
    return "Servidor funcionando!"


@mcp.tool()
def criar_jogo(html: str, chave: str) -> str:
    """Salva um jogo de navegador em HTML."""
    if chave != CHAVE:
        return "Acesso negado."

    if len(html) > 500_000:
        return "Arquivo muito grande."

    pasta = PASTA / uuid4().hex
    pasta.mkdir()
    (pasta / "index.html").write_text(
        html, encoding="utf-8"
    )

    return f"Jogo salvo em {pasta.name}/index.html"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")

import os
from pathlib import Path
from uuid import uuid4

from mcp.server.fastmcp import FastMCP
from starlette.staticfiles import StaticFiles
from starlette.routing import Mount
import uvicorn

mcp = FastMCP(
    "Code Studio",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000"))
)

PASTA = Path("workspace").resolve()
PASTA.mkdir(exist_ok=True)

CHAVE = os.environ["STUDIO_KEY"]

URL_BASE = os.environ.get(
    "RENDER_EXTERNAL_URL", ""
).rstrip("/")


@mcp.tool()
def status() -> str:
    return "Servidor funcionando!"


@mcp.tool()
def criar_jogo(html: str, chave: str) -> str:
    """Salva um jogo HTML e retorna o link público."""

    if chave != CHAVE:
        return "Acesso negado."

    if len(html) > 500_000:
        return "Arquivo muito grande."

    identificador = uuid4().hex
    pasta = PASTA / identificador
    pasta.mkdir()

    (pasta / "index.html").write_text(
        html, encoding="utf-8"
    )

    if not URL_BASE:
        return f"Jogo salvo em {identificador}/index.html"

    return f"{URL_BASE}/jogos/{identificador}/index.html"


app = mcp.streamable_http_app()

app.router.routes.append(
    Mount(
        "/jogos",
        app=StaticFiles(directory=str(PASTA))
    )
)


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000"))
    )

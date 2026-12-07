from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.routers import auth, questionario, usuarios

# As tabelas são criadas e versionadas pelo Alembic (pasta migrations/): alembic upgrade head
app = FastAPI(
    title="Prisma API",
    description="API da pesquisa acadêmica de TCC.",
)


@app.exception_handler(RequestValidationError)
async def erro_de_validacao(_: Request, erro: RequestValidationError) -> JSONResponse:
    """Erros 422 sem o valor enviado: o padrão do FastAPI repete o `input`, o que devolveria
    a senha digitada (e CPF, e-mail, respostas abertas) no corpo da resposta e nos logs."""
    detalhes = [
        {"type": e["type"], "loc": list(e["loc"]), "msg": e["msg"]} for e in erro.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": detalhes})


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(usuarios.router, prefix="/api")
app.include_router(questionario.router, prefix="/api")


@app.get("/api/health", tags=["Status"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/coleta", tags=["Status"])
def coleta() -> dict[str, bool]:
    """Se a coleta acabou (COLETA_ENCERRADA): o site troca o cadastro e o questionário por um aviso."""
    return {"encerrada": settings.coleta_encerrada}

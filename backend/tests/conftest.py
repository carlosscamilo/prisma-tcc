import os

# Os testes usam SQLite em memória e não dependem do PostgreSQL estar rodando
os.environ["SECRET_KEY"] = "chave-de-teste-com-pelo-menos-32-bytes-de-tamanho"
os.environ["DATABASE_URL"] = "sqlite://"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture
def fabrica_sessao():
    # Banco em memória, novo a cada teste
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture
def db(fabrica_sessao):
    with fabrica_sessao() as sessao:
        yield sessao


@pytest.fixture
def client(fabrica_sessao):
    def get_db_teste():
        with fabrica_sessao() as sessao:
            yield sessao

    app.dependency_overrides[get_db] = get_db_teste
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

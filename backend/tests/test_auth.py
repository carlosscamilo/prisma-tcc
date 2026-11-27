from app.cpf import cpf_valido

USUARIO = {
    "nome": "Luciana Oliveira",
    "cpf": "529.982.247-25",
    "email": "Luciana@Exemplo.com",
    "senha": "senhaforte123",
}


def cadastrar(client, **alteracoes):
    return client.post("/api/auth/cadastro", json={**USUARIO, **alteracoes})


def login(client, cpf=USUARIO["cpf"], senha=USUARIO["senha"], **extras):
    return client.post("/api/auth/login", json={"cpf": cpf, "senha": senha, **extras})


def test_cpf_valido():
    assert cpf_valido("52998224725")
    assert cpf_valido("11144477735")
    assert not cpf_valido("52998224724")
    assert not cpf_valido("11111111111")
    assert not cpf_valido("123")


def test_cadastro_normaliza_e_nao_expoe_senha(client):
    resposta = cadastrar(client, nome="  Luciana   Oliveira ")

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["cpf"] == "52998224725"
    assert corpo["email"] == "luciana@exemplo.com"
    assert corpo["nome"] == "Luciana Oliveira"
    assert "senha" not in corpo and "senha_hash" not in corpo


def test_cadastro_rejeita_dados_invalidos(client):
    assert cadastrar(client, cpf="123.456.789-00").status_code == 422
    assert cadastrar(client, email="nao-e-email").status_code == 422
    assert cadastrar(client, senha="curta").status_code == 422
    assert cadastrar(client, nome="Luciana").status_code == 422


def test_erro_de_validacao_nao_devolve_o_que_foi_enviado(client):
    """O 422 padrão do FastAPI repete o `input`: devolveria a senha digitada."""
    resposta = cadastrar(client, senha="segredo", cpf="123.456.789-00")

    assert resposta.status_code == 422
    assert "segredo" not in resposta.text and "123.456.789-00" not in resposta.text
    erros = {e["loc"][-1]: e for e in resposta.json()["detail"]}
    assert set(erros) == {"senha", "cpf"}
    assert set(erros["senha"]) == {"type", "loc", "msg"}
    assert erros["cpf"]["msg"] == "Value error, CPF inválido."  # o frontend ainda lê a mensagem


def test_cadastro_duplicado(client):
    assert cadastrar(client).status_code == 201

    resposta = cadastrar(client, email="outro@exemplo.com")
    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "CPF já cadastrado."

    resposta = cadastrar(client, cpf="111.444.777-35", email="luciana@exemplo.com")
    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "E-mail já cadastrado."


def test_login_com_e_sem_mascara(client):
    cadastrar(client)

    for cpf in ("529.982.247-25", "52998224725"):
        resposta = login(client, cpf=cpf)
        assert resposta.status_code == 200
        corpo = resposta.json()
        assert corpo["token_type"] == "bearer"
        assert corpo["access_token"]
        assert corpo["usuario"]["nome"] == "Luciana Oliveira"


def test_login_lembrar_aumenta_validade_do_token(client):
    cadastrar(client)

    assert login(client).json()["expires_in"] == 60 * 60
    assert login(client, lembrar=True).json()["expires_in"] == 7 * 24 * 60 * 60


def test_login_invalido(client):
    cadastrar(client)

    senha_errada = login(client, senha="senhaerrada")
    cpf_inexistente = login(client, cpf="111.444.777-35")

    assert senha_errada.status_code == cpf_inexistente.status_code == 401
    assert senha_errada.json() == cpf_inexistente.json() == {"detail": "CPF ou senha inválidos."}


def test_usuario_logado(client):
    cadastrar(client)
    token = login(client).json()["access_token"]

    resposta = client.get("/api/usuarios/me", headers={"Authorization": f"Bearer {token}"})
    assert resposta.status_code == 200
    assert resposta.json()["cpf"] == "52998224725"


def test_usuario_logado_sem_token_ou_token_invalido(client):
    assert client.get("/api/usuarios/me").status_code == 401
    resposta = client.get("/api/usuarios/me", headers={"Authorization": "Bearer invalido"})
    assert resposta.status_code == 401

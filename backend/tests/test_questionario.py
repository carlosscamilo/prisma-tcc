import pytest
from sqlalchemy import select

from app import questionario_v3
from app.models import Participacao, Pergunta, Resposta, Usuario
from app.seed import carregar


@pytest.fixture
def questionario(client, db):
    carregar(db)


@pytest.fixture
def auth(client):
    def criar(cpf="529.982.247-25", email="luciana@exemplo.com"):
        client.post(
            "/api/auth/cadastro",
            json={"nome": "Luciana Oliveira", "cpf": cpf, "email": email, "senha": "senhaforte123"},
        )
        token = client.post("/api/auth/login", json={"cpf": cpf, "senha": "senhaforte123"}).json()
        return {"Authorization": f"Bearer {token['access_token']}"}

    return criar


@pytest.fixture
def estrutura(client, auth, questionario):
    """Questionário como o frontend recebe, indexado por código."""
    corpo = client.get("/api/questionario", headers=auth()).json()
    escalas = {e["id"]: e["opcoes"] for e in corpo["escalas"]}
    perguntas = {p["codigo"]: p for p in corpo["perguntas"]}
    for p in perguntas.values():
        if p["escala_id"]:
            p["opcoes"] = escalas[p["escala_id"]]
    return perguntas


def opcao(perguntas, codigo, posicao=0):
    p = perguntas[codigo]
    fonte = perguntas[next(c for c, q in perguntas.items() if q["id"] == p["opcoes_de_id"])] if p["opcoes_de_id"] else p
    return fonte["opcoes"][posicao]["id"]


def por_codigo(perguntas, codigo, codigo_opcao):
    return next(o["id"] for o in perguntas[codigo]["opcoes"] if o["codigo"] == codigo_opcao)


def resposta_padrao(perguntas, codigo):
    """Uma resposta válida qualquer para a pergunta."""
    p = perguntas[codigo]
    if p["tipo"] == "unica":
        return {"pergunta_id": p["id"], "opcao_id": opcao(perguntas, codigo)}
    if p["tipo"] == "multipla":
        return {"pergunta_id": p["id"], "opcoes": [opcao(perguntas, codigo)]}
    if p["tipo"] == "matriz":
        itens = [{"subitem_id": s["id"], "opcao_id": opcao(perguntas, codigo)} for s in p["subitens"]]
        return {"pergunta_id": p["id"], "itens": itens}
    return {"pergunta_id": p["id"], "texto": "Resposta livre."}


def responder_tudo(perguntas, exceto=()):
    respostas = []
    for codigo in perguntas:
        if codigo in exceto or codigo == "2.5":  # 2.5 depende do 1.2
            continue
        respostas.append(resposta_padrao(perguntas, codigo))
    # 1.2: autocompletar (sem agente)  /  6.A: "Concordo" (valor 4 = 4ª opção)
    respostas = [r for r in respostas if r["pergunta_id"] != perguntas["6.A"]["id"]]
    respostas.append({"pergunta_id": perguntas["6.A"]["id"], "opcao_id": opcao(perguntas, "6.A", 3)})
    return {"respostas": respostas}


def test_rotas_exigem_login(client):
    assert client.get("/api/questionario").status_code == 401
    assert client.get("/api/questionario/participacao").status_code == 401
    assert client.post("/api/questionario/iniciar").status_code == 401
    assert client.put("/api/questionario/respostas", json={"respostas": []}).status_code == 401
    assert client.post("/api/questionario/concluir").status_code == 401


def test_estrutura_do_v2(estrutura):
    assert list(estrutura)[:3] == ["0.1", "0.2", "1.1"]
    assert len(estrutura) == len(questionario_v3.PERGUNTAS)
    assert [s["codigo"] for s in estrutura["3"]["subitens"]][-1] == "3.10"
    assert len(estrutura["6.1"]["opcoes"]) == 5
    assert estrutura["2.5"]["condicao"] == {"pergunta": "1.2", "alguma_opcao": ["ide_agente", "agente_terminal"]}
    assert estrutura["1.3"]["opcoes_de_id"] == estrutura["1.2"]["id"]
    # o gabarito da checagem de atenção e os valores numéricos não saem da API
    assert "valor_esperado" not in estrutura["6.A"]
    assert "valor" not in estrutura["6.A"]["opcoes"][0]
    # o frontend só envia as respostas no fim: precisa saber quais opções encerram a participação
    assert estrutura["0.2"]["opcoes"][1]["encerra"] is True
    assert estrutura["0.2"]["opcoes"][0]["encerra"] is False


def test_contagem_de_respostas_bate_com_o_documento(estrutura):
    """questionario_v3.md: 40 perguntas e 48 respostas (contando subitens e o filtro, sem TCLE e 6.A)."""
    fora = {"0.1", "6.A"}
    respostas = sum(len(p["subitens"]) or 1 for c, p in estrutura.items() if c not in fora)
    assert respostas == 48


def test_fluxo_completo(client, auth, estrutura, db):
    headers = auth()
    assert client.get("/api/questionario/participacao", headers=headers).json()["status"] == "nao_iniciada"

    iniciada = client.post("/api/questionario/iniciar", headers=headers).json()
    assert iniciada["status"] == "em_andamento"
    assert sorted(iniciada["ordem_aleatoria"]["bloco5"]) == ["5.1", "5.2", "5.3"]

    salvar = client.put("/api/questionario/respostas", headers=headers, json=responder_tudo(estrutura))
    assert salvar.status_code == 200, salvar.json()

    concluida = client.post("/api/questionario/concluir", headers=headers).json()
    assert concluida["status"] == "concluida"
    assert concluida["tempo_resposta_segundos"] >= 0

    participacao = db.scalar(select(Participacao))
    assert participacao.atencao_ok is True
    # 3: uma linha por subitem, com o valor numérico copiado para a análise
    linhas_bloco3 = db.scalars(select(Resposta).where(Resposta.pergunta_id == estrutura["3"]["id"])).all()
    assert len(linhas_bloco3) == 10
    assert all(r.valor is None for r in linhas_bloco3)  # 1ª opção = "Não faço essa tarefa"

    assert client.post("/api/questionario/concluir", headers=headers).status_code == 409
    assert client.put("/api/questionario/respostas", headers=headers, json=responder_tudo(estrutura)).status_code == 409


def test_salvar_por_bloco_e_retomar(client, auth, estrutura, db):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    bloco0 = {"respostas": [resposta_padrao(estrutura, "0.1"), resposta_padrao(estrutura, "0.2")]}
    assert client.put("/api/questionario/respostas", headers=headers, json=bloco0).status_code == 200

    # reenviar a mesma pergunta substitui a resposta anterior
    p11 = estrutura["1.1"]
    for posicao in (0, 2):
        envio = {"respostas": [{"pergunta_id": p11["id"], "opcao_id": p11["opcoes"][posicao]["id"]}]}
        client.put("/api/questionario/respostas", headers=headers, json=envio)

    salvas = client.get("/api/questionario/respostas", headers=headers).json()
    assert [r["pergunta_id"] for r in salvas] == [estrutura[c]["id"] for c in ("0.1", "0.2", "1.1")]
    assert salvas[2]["opcao_id"] == p11["opcoes"][2]["id"]

    faltam = client.post("/api/questionario/concluir", headers=headers)
    assert faltam.status_code == 422
    assert faltam.json()["detail"].startswith("Faltam respostas: 1.2, 1.3, 1.4")


@pytest.mark.parametrize("codigo, posicao", [("0.1", 1), ("0.2", 1)])
def test_tcle_recusado_ou_filtro_encerra(client, auth, estrutura, db, codigo, posicao):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    envio = {"respostas": [{"pergunta_id": estrutura[codigo]["id"], "opcao_id": opcao(estrutura, codigo, posicao)}]}

    status = client.put("/api/questionario/respostas", headers=headers, json=envio).json()

    assert status["status"] == "inelegivel"
    assert db.scalar(select(Participacao)).usuario_id is None
    assert client.get("/api/questionario/participacao", headers=headers).json()["status"] == "encerrada"
    assert client.put("/api/questionario/respostas", headers=headers, json=envio).status_code == 409


def test_pergunta_condicional_e_opcoes_de(client, auth, estrutura, db):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    p12, p13, p25 = estrutura["1.2"], estrutura["1.3"], estrutura["2.5"]
    autocompletar = por_codigo(estrutura, "1.2", "autocompletar")
    ide = por_codigo(estrutura, "1.2", "ide_agente")
    conversa = por_codigo(estrutura, "1.2", "conversa")

    def put(*respostas):
        return client.put("/api/questionario/respostas", headers=headers, json={"respostas": list(respostas)})

    # sem agente no 1.2, o 2.5 não se aplica
    r = put({"pergunta_id": p12["id"], "opcoes": [autocompletar]}, resposta_padrao(estrutura, "2.5"))
    assert r.status_code == 422 and "2.5" in r.json()["detail"]

    # 1.3 só aceita o que foi marcado no 1.2 (mesmo enviado junto)
    r = put({"pergunta_id": p12["id"], "opcoes": [ide]}, {"pergunta_id": p13["id"], "opcao_id": conversa})
    assert r.status_code == 422
    r = put(
        {"pergunta_id": p12["id"], "opcoes": [ide, conversa]},
        {"pergunta_id": p13["id"], "opcao_id": ide},
        {"pergunta_id": p25["id"], "itens": [{"subitem_id": s["id"], "opcao_id": opcao(estrutura, "2.5")} for s in p25["subitens"]]},
    )
    assert r.status_code == 200, r.json()


def test_anos_na_graduacao_so_para_estudantes_de_graduacao(client, auth, estrutura, db):
    """7.6 (v2) só aparece para quem marcou "Estudante de graduação" ou "Estudante e profissional" no 1.1."""
    assert estrutura["7.6"]["condicao"] == {"pergunta": "1.1", "alguma_opcao": ["graduacao", "estudante_profissional"]}
    assert len(estrutura["7.6"]["opcoes"]) == 6

    # Profissional: o 7.6 não se aplica e não é exigido para concluir
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    profissional = {"pergunta_id": estrutura["1.1"]["id"], "opcao_id": por_codigo(estrutura, "1.1", "profissional")}
    r = client.put("/api/questionario/respostas", headers=headers, json={"respostas": [profissional, resposta_padrao(estrutura, "7.6")]})
    assert r.status_code == 422 and "7.6" in r.json()["detail"]

    envio = responder_tudo(estrutura, exceto=("1.1", "7.6"))
    envio["respostas"].append(profissional)
    assert client.put("/api/questionario/respostas", headers=headers, json=envio).status_code == 200
    assert client.post("/api/questionario/concluir", headers=headers).json()["status"] == "concluida"

    # Estudante e profissional: o 7.6 passa a ser obrigatório
    headers = auth(cpf="111.444.777-35", email="outra@exemplo.com")
    client.post("/api/questionario/iniciar", headers=headers)
    envio = responder_tudo(estrutura, exceto=("1.1", "7.6"))
    envio["respostas"].append({"pergunta_id": estrutura["1.1"]["id"], "opcao_id": por_codigo(estrutura, "1.1", "estudante_profissional")})
    assert client.put("/api/questionario/respostas", headers=headers, json=envio).status_code == 200
    r = client.post("/api/questionario/concluir", headers=headers)
    assert r.status_code == 422 and "7.6" in str(r.json()["detail"])


@pytest.mark.parametrize(
    "montar, trecho",
    [
        # "Outra" sem texto
        (lambda e: {"pergunta_id": e["1.2"]["id"], "opcoes": [por_codigo(e, "1.2", "outra")]}, "Outra"),
        # "Nenhuma dessas" junto com outra opção
        (
            lambda e: {"pergunta_id": e["4.5"]["id"], "opcoes": [por_codigo(e, "4.5", "projetar"), por_codigo(e, "4.5", "nenhuma")]},
            "Nenhuma dessas",
        ),
        # matriz incompleta
        (
            lambda e: {"pergunta_id": e["4.2"]["id"], "itens": [{"subitem_id": e["4.2"]["subitens"][0]["id"], "opcao_id": opcao(e, "4.2")}]},
            "todas as linhas",
        ),
        # opção de outra pergunta
        (lambda e: {"pergunta_id": e["1.1"]["id"], "opcao_id": opcao(e, "1.4")}, "opção inválida"),
        # campo errado para o tipo
        (lambda e: {"pergunta_id": e["1.1"]["id"], "opcoes": [opcao(e, "1.1")]}, "opcao_id"),
    ],
)
def test_envios_invalidos_nao_gravam_nada(client, auth, estrutura, db, montar, trecho):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)

    resposta = client.put("/api/questionario/respostas", headers=headers, json={"respostas": [montar(estrutura)]})

    assert resposta.status_code == 422
    assert trecho in resposta.json()["detail"]
    assert db.scalars(select(Resposta)).all() == []


def test_outra_guarda_o_texto(client, auth, estrutura, db):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    envio = {"pergunta_id": estrutura["1.2"]["id"], "opcoes": [opcao(estrutura, "1.2", 0), por_codigo(estrutura, "1.2", "outra")], "texto": " Tabnine "}

    assert client.put("/api/questionario/respostas", headers=headers, json={"respostas": [envio]}).status_code == 200
    assert sorted(filter(None, db.scalars(select(Resposta.texto)))) == ["Tabnine"]


def test_checagem_de_atencao_errada_fica_registrada(client, auth, estrutura, db):
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    envio = responder_tudo(estrutura)
    for r in envio["respostas"]:
        if r["pergunta_id"] == estrutura["6.A"]["id"]:
            r["opcao_id"] = opcao(estrutura, "6.A", 0)
    client.put("/api/questionario/respostas", headers=headers, json=envio)

    assert client.post("/api/questionario/concluir", headers=headers).json()["status"] == "concluida"
    assert db.scalar(select(Participacao)).atencao_ok is False


def test_participacoes_sao_por_usuario(client, auth, estrutura):
    luciana = auth()
    outra = auth(cpf="111.444.777-35", email="outra@exemplo.com")
    client.post("/api/questionario/iniciar", headers=luciana)

    assert client.get("/api/questionario/participacao", headers=outra).json()["status"] == "nao_iniciada"
    assert client.get("/api/questionario/respostas", headers=outra).json() == []


def test_pergunta_desativada_nao_aparece(client, auth, questionario, db):
    pergunta = db.scalar(select(Pergunta).where(Pergunta.codigo == "6.3"))
    pergunta.ativa = False
    db.commit()

    corpo = client.get("/api/questionario", headers=auth()).json()
    assert "6.3" not in [p["codigo"] for p in corpo["perguntas"]]


def test_seed_e_idempotente(db):
    assert carregar(db) == (len(questionario_v3.MODULOS), len(questionario_v3.PERGUNTAS))
    assert carregar(db) == (0, 0)


def test_seed_rejeita_pergunta_mal_definida(db):
    invalida = [{"codigo": "1", "modulo": 0, "tipo": "unica", "enunciado": "?"}]  # sem opções
    with pytest.raises(ValueError):
        carregar(db, perguntas=invalida)


def test_concluir_desvincula_a_participacao_do_usuario(client, auth, estrutura, db):
    """Anonimato: depois de concluir, nada liga as respostas à conta de quem respondeu."""
    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    client.put("/api/questionario/respostas", headers=headers, json=responder_tudo(estrutura))
    assert client.get("/api/questionario/respostas", headers=headers).json() != []

    final = client.post("/api/questionario/concluir", headers=headers).json()
    assert final["status"] == "concluida"  # o resultado é devolvido uma única vez, nesta resposta

    db.expire_all()
    participacao = db.scalar(select(Participacao))
    usuario = db.scalar(select(Usuario))
    assert participacao.usuario_id is None
    assert usuario.respondeu is True
    assert len(participacao.respostas) > 0  # as respostas continuam para a análise

    # o usuário só sabe que participou; não consegue ver nem refazer
    assert client.get("/api/questionario/participacao", headers=headers).json() == {
        "status": "encerrada", "iniciada_em": None, "concluida_em": None,
        "tempo_resposta_segundos": None, "ordem_aleatoria": None,
    }
    assert client.get("/api/questionario/respostas", headers=headers).json() == []
    assert client.post("/api/questionario/iniciar", headers=headers).status_code == 409
    assert client.post("/api/questionario/concluir", headers=headers).status_code == 409


def test_cadastro_guarda_so_a_data(client, auth, db):
    auth()
    from datetime import date

    assert isinstance(db.scalar(select(Usuario.criado_em)), date)


def test_seed_atualiza_o_texto_do_termo(db, questionario):
    """A carga não mexe em perguntas existentes, exceto no texto do TCLE (que não é dado de análise)."""
    from app.seed import carregar

    termo = db.scalar(select(Pergunta).where(Pergunta.codigo == questionario_v3.CODIGO_TERMO))
    outra = db.scalar(select(Pergunta).where(Pergunta.codigo == "1.2"))
    termo.instrucao, outra.instrucao = "texto antigo", "instrução antiga"
    db.commit()

    carregar(db)

    db.refresh(termo), db.refresh(outra)
    assert termo.instrucao == questionario_v3.TERMO
    assert outra.instrucao == "instrução antiga"


def test_abertas_sao_obrigatorias(client, auth, estrutura):
    abertas = [c for c, p in estrutura.items() if p["tipo"] == "aberta"]
    assert abertas == ["5.4"]
    assert all(estrutura[c]["obrigatoria"] for c in abertas)

    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    envio = responder_tudo(estrutura)
    for r in envio["respostas"]:
        if r["pergunta_id"] == estrutura["5.4"]["id"]:
            r["texto"] = "   "
    resposta = client.put("/api/questionario/respostas", json=envio, headers=headers)
    assert resposta.status_code == 422
    assert "5.4" in resposta.text


def test_seed_atualiza_a_obrigatoriedade(db, questionario):
    from app.seed import carregar

    aberta = db.scalar(select(Pergunta).where(Pergunta.codigo == "5.4"))
    aberta.obrigatoria = False
    db.commit()

    carregar(db)

    db.refresh(aberta)
    assert aberta.obrigatoria is True


def test_carga_nao_mistura_versoes(db):
    """Banco com outra versão (código que saiu ou enunciado diferente): a carga para sem alterar nada."""
    from app.seed import VersaoDiferente, carregar

    antiga = [dict(p) for p in questionario_v3.PERGUNTAS] + [
        {"codigo": "6.10", "modulo": 6, "tipo": "aberta", "enunciado": "Pergunta que saiu."}
    ]
    carregar(db, perguntas=antiga)
    with pytest.raises(VersaoDiferente, match="6.10 não existe mais"):
        carregar(db)

    db.rollback()
    pergunta = db.scalar(select(Pergunta).where(Pergunta.codigo == "6.10"))
    db.delete(pergunta)
    outra = db.scalar(select(Pergunta).where(Pergunta.codigo == "2.3"))
    outra.enunciado = "Enunciado da versão anterior"
    db.commit()
    with pytest.raises(VersaoDiferente, match="2.3 mudou de enunciado"):
        carregar(db)


def test_recarregar_troca_a_versao_e_apaga_participacoes(client, auth, estrutura, db):
    from app.models import Participacao, Usuario
    from app.seed import apagar_questionario, carregar, divergencias

    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    client.put("/api/questionario/respostas", headers=headers, json=responder_tudo(estrutura))
    assert client.post("/api/questionario/concluir", headers=headers).json()["status"] == "concluida"

    # simula um banco com a versão anterior
    db.scalar(select(Pergunta).where(Pergunta.codigo == "2.3")).enunciado = "Enunciado antigo"
    db.commit()
    assert divergencias(db, questionario_v3.PERGUNTAS) == ["2.3 mudou de enunciado"]

    assert apagar_questionario(db) == 1
    assert carregar(db) == (len(questionario_v3.MODULOS), len(questionario_v3.PERGUNTAS))
    assert divergencias(db, questionario_v3.PERGUNTAS) == []
    assert db.scalar(select(Participacao)) is None
    assert db.scalar(select(Usuario)).respondeu is False  # a conta fica e pode responder de novo
    assert client.get("/api/questionario/participacao", headers=headers).json()["status"] == "nao_iniciada"


@pytest.mark.parametrize("pedido", [None, "v2", "V3 errado"])
def test_deploy_nao_troca_versao_sem_o_pedido_exato(db, monkeypatch, pedido):
    """Sem RECARREGAR_QUESTIONARIO igual à versão do código, o deploy para em vez de apagar dados."""
    from app.config import settings
    from app.implantar import preparar_questionario
    from app.seed import VersaoDiferente, carregar

    carregar(db)
    db.scalar(select(Pergunta).where(Pergunta.codigo == "2.3")).enunciado = "Enunciado antigo"
    db.commit()
    monkeypatch.setattr(settings, "recarregar_questionario", pedido)
    with pytest.raises(VersaoDiferente):
        preparar_questionario(db)


def test_deploy_troca_versao_com_o_pedido(client, auth, estrutura, db, monkeypatch, capsys):
    from app.config import settings
    from app.implantar import preparar_questionario
    from app.models import Participacao
    from app.seed import divergencias

    headers = auth()
    client.post("/api/questionario/iniciar", headers=headers)
    db.scalar(select(Pergunta).where(Pergunta.codigo == "2.3")).enunciado = "Enunciado antigo"
    db.commit()

    monkeypatch.setattr(settings, "recarregar_questionario", "v3")
    preparar_questionario(db)
    assert "1 participação(ões) apagada(s)" in capsys.readouterr().out
    assert db.scalar(select(Participacao)) is None
    assert divergencias(db, questionario_v3.PERGUNTAS) == []

    # Variável esquecida: no deploy seguinte, nada é apagado
    client.post("/api/questionario/iniciar", headers=headers)
    preparar_questionario(db)
    assert "nada foi apagado" in capsys.readouterr().out
    assert db.scalar(select(Participacao)) is not None


def test_coleta_encerrada_bloqueia_cadastro_e_respostas(client, auth, estrutura, db, monkeypatch):
    from app.config import settings

    headers = auth()  # conta criada antes do encerramento
    client.post("/api/questionario/iniciar", headers=headers)
    assert client.get("/api/coleta").json() == {"encerrada": False}

    monkeypatch.setattr(settings, "coleta_encerrada", True)
    assert client.get("/api/coleta").json() == {"encerrada": True}

    novo = client.post(
        "/api/auth/cadastro",
        json={"nome": "Pedro Souza", "cpf": "111.444.777-35", "email": "pedro@exemplo.com", "senha": "senhaforte123"},
    )
    assert novo.status_code == 403
    assert "encerrada" in novo.json()["detail"]
    assert db.scalar(select(Usuario).where(Usuario.email == "pedro@exemplo.com")) is None

    envio = responder_tudo(estrutura)
    assert client.put("/api/questionario/respostas", json=envio, headers=headers).status_code == 403
    assert client.post("/api/questionario/concluir", headers=headers).status_code == 403
    assert client.post("/api/questionario/iniciar", headers=headers).status_code == 403
    assert db.scalars(select(Resposta)).all() == []

    # Login e leitura continuam funcionando
    assert client.post("/api/auth/login", json={"cpf": "529.982.247-25", "senha": "senhaforte123"}).status_code == 200
    assert client.get("/api/questionario/participacao", headers=headers).json()["status"] == "em_andamento"

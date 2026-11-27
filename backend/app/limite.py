"""Limite simples de pedidos por chave (e-mail, IP), em memória.

Suficiente para um único processo da API. Se a API rodar em vários processos ou servidores,
cada um terá a própria contagem; aí o limite deve ir para um armazenamento compartilhado (ex.: Redis).
"""

import time
from collections import defaultdict, deque
from threading import Lock


class Limitador:
    def __init__(self, maximo: int, janela_segundos: int):
        self.maximo = maximo
        self.janela = janela_segundos
        self._pedidos: dict[str, deque[float]] = defaultdict(deque)
        self._trava = Lock()

    def permitir(self, chave: str) -> bool:
        """Registra o pedido e diz se ainda está dentro do limite."""
        agora = time.monotonic()
        with self._trava:
            fila = self._pedidos[chave]
            while fila and fila[0] <= agora - self.janela:
                fila.popleft()
            if len(fila) >= self.maximo:
                return False
            fila.append(agora)
            return True

    def limpar(self) -> None:
        with self._trava:
            self._pedidos.clear()

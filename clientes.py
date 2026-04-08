from dataclasses import dataclass
from typing import Optional


@dataclass
class Cliente:
    nome: str
    cpf: str
    telefone: str
    email: str
    cidade: str
    estado: str

    def as_tuple(self) -> tuple:
        """Retorna os campos como tupla para exibição na tabela."""
        return (
            self.nome,
            self.cpf,
            self.telefone,
            self.email,
            self.cidade,
            self.estado,
        )


class RepositorioClientes:
    """Repositório em memória para operações CRUD de clientes."""

    def __init__(self) -> None:
        self._clientes: list[Cliente] = []

    # ── Consulta ─────────────────────────────────────────────────────────────

    def listar(self) -> list[Cliente]:
        """Retorna uma cópia da lista de clientes."""
        return list(self._clientes)

    def buscar(self, indice: int) -> Optional[Cliente]:
        """Retorna o cliente pelo índice ou None se não existir."""
        if 0 <= indice < len(self._clientes):
            return self._clientes[indice]
        return None

    # ── Mutação ──────────────────────────────────────────────────────────────

    def adicionar(self, cliente: Cliente) -> Cliente:
        """Persiste um novo cliente e o retorna."""
        self._clientes.append(cliente)
        return cliente

    def remover(self, indice: int) -> Optional[Cliente]:
        """Remove e retorna o cliente pelo índice ou None se inválido."""
        if 0 <= indice < len(self._clientes):
            return self._clientes.pop(indice)
        return None

    # ── Dunder ───────────────────────────────────────────────────────────────

    def __len__(self) -> int:
        return len(self._clientes)
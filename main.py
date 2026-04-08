import tkinter as tk
from tkinter import messagebox

from clientes import Cliente, RepositorioClientes
import interface as ui


class App:
    """Controlador principal — conecta a UI ao repositório de dados."""

    def __init__(self, janela: tk.Tk) -> None:
        self._repo   = RepositorioClientes()
        self._janela = janela

        self._construir_ui()

    # ── Construção ────────────────────────────────────────────────────────────

    def _construir_ui(self) -> None:
        ui.criar_header(self._janela)
        self._campos = ui.criar_formulario(self._janela)
        ui.criar_botoes(
            self._janela,
            cmd_salvar  = self._salvar,
            cmd_limpar  = self._limpar,
            cmd_excluir = self._excluir,
        )
        self._tabela = ui.criar_tabela(self._janela)
        self._campos["nome"].focus()

    # ── Callbacks ─────────────────────────────────────────────────────────────

    def _salvar(self) -> None:
        nome = self._campos["nome"].get().strip()

        if not nome:
            messagebox.showwarning("Campo obrigatório", "Preencha o nome do cliente.")
            self._campos["nome"].focus()
            return

        cliente = Cliente(
            nome     = nome,
            cpf      = self._campos["cpf"].get().strip(),
            telefone = self._campos["telefone"].get().strip(),
            email    = self._campos["email"].get().strip(),
            cidade   = self._campos["cidade"].get().strip(),
            estado   = self._campos["estado"].get()[:2],
        )

        self._repo.adicionar(cliente)
        self._atualizar_tabela()
        self._limpar()
        messagebox.showinfo("Sucesso", f"Cliente '{nome}' cadastrado com sucesso!")

    def _limpar(self) -> None:
        for key in ("nome", "cpf", "telefone", "email", "cidade"):
            self._campos[key].delete(0, tk.END)

        self._campos["estado"].set("SP - São Paulo")
        self._campos["nome"].focus()

    def _excluir(self) -> None:
        selecionado = self._tabela.selection()

        if not selecionado:
            messagebox.showwarning("Nenhum selecionado", "Selecione um cliente na tabela.")
            return

        indice  = self._tabela.index(selecionado[0])
        cliente = self._repo.buscar(indice)

        if cliente and messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o cliente '{cliente.nome}'?",
        ):
            self._repo.remover(indice)
            self._atualizar_tabela()

    # ── Auxiliares ────────────────────────────────────────────────────────────

    def _atualizar_tabela(self) -> None:
        ui.atualizar_tabela(self._tabela, self._repo.listar())


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    janela = ui.criar_janela()
    App(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
import tkinter as tk
from tkinter import ttk
from typing import Callable


# ── Constantes de design ──────────────────────────────────────────────────────

TITULO_APP   = "Cadastro de Clientes"
GEOMETRIA    = "760x640"

COR_PRIMARIA  = "#185FA5"
COR_PERIGO    = "#A32D2D"
COR_NEUTRO    = "#666461"
COR_FUNDO     = "#F4F4F4"
COR_BRANCO    = "#FFFFFF"
COR_LINHA_PAR = "#EEF3FA"

FONTE_PADRAO  = ("Segoe UI", 10)
FONTE_TITULO  = ("Segoe UI", 13, "bold")
FONTE_LABEL   = ("Segoe UI", 9)
FONTE_TABELA  = ("Segoe UI", 9)

ESTADOS: list[str] = [
    "AC - Acre",            "AL - Alagoas",          "AM - Amazonas",
    "AP - Amapá",           "BA - Bahia",             "CE - Ceará",
    "DF - Distrito Federal","ES - Espírito Santo",    "GO - Goiás",
    "MA - Maranhão",        "MG - Minas Gerais",      "MS - Mato Grosso do Sul",
    "MT - Mato Grosso",     "PA - Pará",              "PB - Paraíba",
    "PE - Pernambuco",      "PI - Piauí",             "PR - Paraná",
    "RJ - Rio de Janeiro",  "RN - Rio Grande do Norte","RO - Rondônia",
    "RR - Roraima",         "RS - Rio Grande do Sul", "SC - Santa Catarina",
    "SE - Sergipe",         "SP - São Paulo",         "TO - Tocantins",
]

COLUNAS_TABELA: dict[str, int] = {
    "Nome": 165, "CPF": 105, "Telefone": 110,
    "E-mail": 175, "Cidade": 100, "Estado": 55,
}


# ── Fábrica de widgets ────────────────────────────────────────────────────────

def _label(parent: tk.Widget, texto: str) -> tk.Label:
    return tk.Label(
        parent, text=texto,
        font=FONTE_LABEL, bg=COR_FUNDO,
        fg="#555555", anchor="w",
    )


def _entry(parent: tk.Widget, largura: int = 30) -> tk.Entry:
    return tk.Entry(
        parent, font=FONTE_PADRAO,
        width=largura, relief="solid", bd=1,
        bg=COR_BRANCO, highlightthickness=1,
        highlightcolor=COR_PRIMARIA,
        highlightbackground="#CCCCCC",
    )


def _botao(
    parent: tk.Widget,
    texto: str,
    cor_fundo: str,
    comando: Callable,
) -> tk.Button:
    return tk.Button(
        parent, text=texto, command=comando,
        font=("Segoe UI", 10, "bold"),
        bg=cor_fundo, fg=COR_BRANCO,
        activebackground=cor_fundo, activeforeground=COR_BRANCO,
        relief="flat", bd=0,
        padx=22, pady=8,
        cursor="hand2",
    )


# ── Seções da janela ──────────────────────────────────────────────────────────

def criar_janela() -> tk.Tk:
    """Inicializa e retorna a janela principal."""
    janela = tk.Tk()
    janela.title(TITULO_APP)
    janela.geometry(GEOMETRIA)
    janela.resizable(True, True)
    janela.configure(bg=COR_FUNDO)
    return janela


def criar_header(janela: tk.Tk) -> None:
    """Faixa de cabeçalho com título do sistema."""
    frame = tk.Frame(janela, bg=COR_PRIMARIA, pady=14)
    frame.pack(fill=tk.X)

    tk.Label(
        frame, text=f"📋  {TITULO_APP}",
        font=FONTE_TITULO, bg=COR_PRIMARIA, fg=COR_BRANCO,
    ).pack()


def criar_formulario(janela: tk.Tk) -> dict[str, tk.Widget]:
    """
    Monta o formulário de cadastro.

    Returns:
        Dicionário com as chaves: nome, cpf, telefone, email, cidade, estado.
    """
    frame = tk.LabelFrame(
        janela, text="  Dados do Cliente  ",
        font=FONTE_LABEL, bg=COR_FUNDO,
        padx=16, pady=12, fg="#333333",
    )
    frame.pack(fill=tk.X, padx=16, pady=(12, 4))

    # Peso das colunas: nome ocupa mais espaço
    for col, peso in enumerate([4, 2, 3, 1]):
        frame.columnconfigure(col, weight=peso)

    def linha(texto: str, row: int, col: int, colspan: int = 1) -> tk.Entry:
        _label(frame, texto).grid(
            row=row * 2, column=col, columnspan=colspan,
            sticky="w", padx=6, pady=(8, 2),
        )
        entry = _entry(frame)
        entry.grid(
            row=row * 2 + 1, column=col, columnspan=colspan,
            sticky="ew", padx=6, pady=(0, 2),
        )
        return entry

    entry_nome     = linha("Nome completo *", 0, 0, colspan=4)
    entry_cpf      = linha("CPF",             1, 0, colspan=2)
    entry_telefone = linha("Telefone",        1, 2, colspan=2)
    entry_email    = linha("E-mail",          2, 0, colspan=4)
    entry_cidade   = linha("Cidade",          3, 0, colspan=3)

    # Estado — combobox
    _label(frame, "Estado").grid(
        row=6, column=3, sticky="w", padx=6, pady=(8, 2),
    )
    combo_estado = ttk.Combobox(
        frame, values=ESTADOS,
        font=FONTE_PADRAO, state="readonly",
    )
    combo_estado.set("SP - São Paulo")
    combo_estado.grid(row=7, column=3, sticky="ew", padx=6, pady=(0, 2))

    return {
        "nome":     entry_nome,
        "cpf":      entry_cpf,
        "telefone": entry_telefone,
        "email":    entry_email,
        "cidade":   entry_cidade,
        "estado":   combo_estado,
    }


def criar_botoes(
    janela: tk.Tk,
    cmd_salvar: Callable,
    cmd_limpar: Callable,
    cmd_excluir: Callable,
) -> None:
    """Faixa de botões de ação na parte inferior."""
    frame = tk.Frame(janela, bg=COR_FUNDO, pady=10)
    frame.pack()

    _botao(frame, "💾  Salvar Cliente",      COR_PRIMARIA, cmd_salvar ).pack(side=tk.LEFT, padx=6)
    _botao(frame, "🗑  Limpar",              COR_NEUTRO,   cmd_limpar ).pack(side=tk.LEFT, padx=6)
    _botao(frame, "❌  Excluir Selecionado", COR_PERIGO,   cmd_excluir).pack(side=tk.LEFT, padx=6)


def criar_tabela(janela: tk.Tk) -> ttk.Treeview:
    """
    Monta a tabela de clientes com scrollbar.

    Returns:
        Widget Treeview configurado.
    """
    frame = tk.LabelFrame(
        janela, text="  Clientes Cadastrados  ",
        font=FONTE_LABEL, bg=COR_FUNDO,
        padx=10, pady=8, fg="#333333",
    )
    frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=(4, 14))

    colunas = list(COLUNAS_TABELA.keys())
    tabela  = ttk.Treeview(frame, columns=colunas, show="headings", height=10)

    for col, largura in COLUNAS_TABELA.items():
        tabela.heading(col, text=col, anchor="w")
        tabela.column(col, width=largura, anchor="w", minwidth=50)

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)

    tabela.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Estilo
    estilo = ttk.Style()
    estilo.configure("Treeview",         font=FONTE_TABELA, rowheight=26, background=COR_BRANCO)
    estilo.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#DDEAF7")
    estilo.map("Treeview", background=[("selected", COR_PRIMARIA)])

    tabela.tag_configure("par",   background=COR_LINHA_PAR)
    tabela.tag_configure("impar", background=COR_BRANCO)

    return tabela


def atualizar_tabela(tabela: ttk.Treeview, clientes: list) -> None:
    """Limpa e repopula a tabela com a lista de clientes fornecida."""
    tabela.delete(*tabela.get_children())

    for i, cliente in enumerate(clientes):
        tabela.insert(
            "", tk.END,
            values=cliente.as_tuple(),
            tags=("par" if i % 2 == 0 else "impar",),
        )
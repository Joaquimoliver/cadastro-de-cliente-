# Cadastro de Clientes

Aplicação desktop em **Python + Tkinter** para cadastro simples de clientes, com interface gráfica e gerenciamento em memória.

## ✨ Funcionalidades

- Cadastro de cliente com os campos:
  - Nome (obrigatório)
  - CPF
  - Telefone
  - E-mail
  - Cidade
  - Estado
- Listagem dos clientes em tabela.
- Exclusão de cliente selecionado na tabela.
- Limpeza rápida do formulário.
- Mensagens visuais de validação, sucesso e confirmação.

## 🧱 Estrutura do projeto

```text
.
├── main.py        # Controlador principal (integra UI e regras)
├── interface.py   # Construção da interface Tkinter
└── clientes.py    # Modelos e repositório em memória
```

### Organização dos módulos

- **`main.py`**
  - Inicializa a janela.
  - Conecta os botões aos callbacks (`salvar`, `limpar`, `excluir`).
  - Faz validação de nome obrigatório.
- **`interface.py`**
  - Centraliza tema, cores e fontes.
  - Cria formulário, botões e tabela (`Treeview`).
- **`clientes.py`**
  - Define o `dataclass Cliente`.
  - Implementa `RepositorioClientes` com operações de adicionar, listar, buscar e remover.

## ▶️ Como executar

### Pré-requisitos

- Python **3.10+** (recomendado)
- Tkinter disponível na instalação do Python

### Execução

No diretório do projeto, rode:

```bash
python main.py
```

A janela do sistema abrirá em seguida.

## 🧪 Validação rápida

Para verificar se os arquivos Python estão com sintaxe válida:

```bash
python -m py_compile main.py interface.py clientes.py
```

## 📌 Observações

- Atualmente os dados são mantidos **apenas em memória**.
- Ao fechar a aplicação, os cadastros não são persistidos.
- Uma evolução natural do projeto é salvar os dados em arquivo (JSON/SQLite) e incluir edição de registros.

## 📄 Licença

Este projeto não possui licença definida no momento.

# 📦 Controle de Estoque | Stock Control System

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🇧🇷 Português

### 📋 Descrição
Sistema de gerenciamento de estoque executado no terminal.
O usuário pode cadastrar produtos, registrar entradas e saídas,
consultar o estoque atual, verificar produtos em falta e visualizar
o histórico completo de movimentações. Conta ainda com função de
desfazer a última operação realizada.

### 🚀 Como executar
**Pré-requisitos:** Python 3.8 ou superior instalado.

```bash
# Clone o repositório
git clone https://github.com/MarcoCostaSilva/controle-estoque-python.git

# Acesse a pasta
cd controle-estoque-python

# Execute o programa
python programa3_estoque.py
```

### 🖥️ Funcionalidades
- 📝 Cadastrar produtos com categoria e estoque mínimo
- 📈 Registrar entradas de produtos
- 📉 Registrar saídas com verificação de estoque disponível
- 📊 Consultar estoque completo com status de cada produto
- 📁 Relatório agrupado por categoria
- ⚠️ Alerta automático de produtos abaixo do mínimo
- 🔴 Identificar produtos zerados e críticos
- 📜 Histórico completo de movimentações
- ↩️ Desfazer a última operação realizada
- 🧪 Carregar dados de exemplo para testes

### 📚 Conceitos aplicados
- **Dicionários** — estrutura principal do estoque `{nome: {quantidade, categoria, minimo}}` e agrupamento por categoria nos relatórios
- **Listas** — histórico cronológico de movimentações com `append()` e iteração
- **Pilhas** — lista usada como pilha (LIFO) com `append()` e `pop()` para a função desfazer
- **Tuplas** — cada movimentação armazenada como tupla imutável `(produto, tipo, quantidade, data)`
- **Sets** — categorias sem duplicatas e identificação de produtos críticos com operações de conjunto (`|`)

### 📁 Estrutura do projeto
```
controle-estoque-python/
├── programa3_estoque.py
└── README.md
```

---

## 🇺🇸 English

### 📋 Description
A stock management system that runs in the terminal.
Users can register products, record stock entries and exits,
check current inventory, identify missing products and view
the full movement history. Also includes an undo function
for the last operation performed.

### 🚀 How to run
**Prerequisites:** Python 3.8 or higher installed.

```bash
# Clone the repository
git clone https://github.com/MarcoCostaSilva/controle-estoque-python.git

# Navigate to the folder
cd controle-estoque-python

# Run the program
python programa3_estoque.py
```

### 🖥️ Features
- 📝 Register products with category and minimum stock level
- 📈 Record stock entries
- 📉 Record stock exits with availability check
- 📊 View full inventory with status for each product
- 📁 Report grouped by category
- ⚠️ Automatic alert for products below minimum stock
- 🔴 Identify out-of-stock and critical products
- 📜 Full movement history log
- ↩️ Undo the last operation performed
- 🧪 Load sample data for testing

### 📚 Concepts applied
- **Dictionaries** — main stock structure `{name: {quantity, category, minimum}}` and grouping by category in reports
- **Lists** — chronological movement history using `append()` and iteration
- **Stacks** — list used as a stack (LIFO) with `append()` and `pop()` for the undo feature
- **Tuples** — each movement stored as an immutable tuple `(product, type, quantity, date)`
- **Sets** — duplicate-free categories and critical product identification using set operations (`|`)

### 📁 Project structure
```
controle-estoque-python/
├── programa3_estoque.py
└── README.md
```

---

*Desenvolvido por [Marco Costa Silva](https://github.com/MarcoCostaSilva) | Developed by [Marco Costa Silva](https://github.com/MarcoCostaSilva)*

# =============================================================
# PROGRAMA 3: SISTEMA DE ESTOQUE DE PRODUTOS
# =============================================================
#
# DESCRIÇÃO DO SISTEMA:
#   Sistema de gerenciamento de estoque executado no terminal.
#   O usuário pode cadastrar produtos, registrar entradas e saídas,
#   consultar o estoque, verificar produtos em falta e visualizar
#   o histórico completo de movimentações.
#
# COMO UTILIZAR:
#   1. Execute no VS Code: python programa-03-estoque.py
#   2. Um menu principal será exibido com todas as opções
#   3. Digite o número da opção desejada e siga as instruções
#   4. Cadastre produtos informando nome, categoria e quantidade
#   5. Registre entradas e saídas de produtos pelo nome
#   6. Consulte relatórios, alertas e histórico pelo menu
#
# COMO CADA CONTEÚDO É USADO NO PROGRAMA:
#
#   5.1 — DICIONÁRIOS:
#     Estrutura principal do estoque: cada produto é uma chave e
#     seus dados (quantidade, categoria, mínimo) são os valores.
#     Também usados para agrupar produtos por categoria nos relatórios.
#     Exemplo: estoque["Arroz"] = {"quantidade": 50, "categoria": ...}
#
#   5.3 — LISTAS:
#     Usadas para armazenar o histórico de movimentações em ordem
#     cronológica, permitindo consultar todas as operações realizadas.
#     Operações: append() para adicionar, iteração para exibir.
#
#   5.3 — PILHAS (list usada como pilha):
#     A pilha de desfazer usa append() para empilhar e pop() para
#     desempilhar, revertendo a última operação realizada no estoque.
#     Segue o princípio LIFO (último a entrar, primeiro a sair).
#
#   5.3 — TUPLAS:
#     Cada registro de movimentação é armazenado como uma tupla
#     imutável: (produto, tipo, quantidade, data), garantindo que
#     o histórico não seja alterado acidentalmente após o registro.
#
#   5.3 — SETS:
#     Usados para armazenar categorias sem repetição e para
#     identificar produtos críticos usando operações de conjunto
#     (união com | , comparação entre sets).
#
# =============================================================

from datetime import datetime

# =============================================================
# ESTRUTURAS DE DADOS GLOBAIS
# =============================================================

# 5.1 — Dicionário: estoque principal {nome: {quantidade, categoria, minimo}}
estoque = {}

# 5.3 — Lista: histórico cronológico de movimentações
historico = []

# 5.3 — Pilha (list com append/pop — LIFO): controle de desfazer
pilha_undo = []

# 5.3 — Set: categorias cadastradas sem repetição
categorias = set()


# =============================================================
# FUNÇÕES DO SISTEMA
# =============================================================

def cadastrar_produto():
    """Cadastra um novo produto no estoque (Dicionário + Set)."""
    print("\n── Cadastrar Produto ──")
    nome = input("Nome do produto: ").strip().title()

    if not nome:
        print("❌ Nome inválido!")
        return

    if nome in estoque:  # 5.1 — Verificação de chave no dicionário
        print(f"⚠️  '{nome}' já está cadastrado.")
        return

    categoria = input("Categoria (ex: Alimentos, Eletrônicos): ").strip().title()

    try:
        quantidade = int(input("Quantidade inicial: "))
        minimo = int(input("Estoque mínimo para alerta: "))
    except ValueError:
        print("❌ Digite apenas números inteiros.")
        return

    # 5.1 — Inserção de novo par chave-valor no dicionário
    estoque[nome] = {
        "quantidade": quantidade,
        "categoria": categoria,
        "minimo": minimo
    }

    # 5.3 — Set: add() garante que não haverá categorias duplicadas
    categorias.add(categoria)

    # 5.3 — Tupla imutável registrada no histórico
    registro = (nome, "ENTRADA INICIAL", quantidade,
                datetime.now().strftime("%d/%m/%Y %H:%M"))

    # 5.3 — Lista: append() adiciona ao final do histórico
    historico.append(registro)

    # 5.3 — Pilha: empilha estado para possível desfazer
    pilha_undo.append(("cadastro", nome, estoque[nome].copy()))

    print(f"✅ Produto '{nome}' cadastrado com sucesso!")


def registrar_movimentacao(tipo):
    """Registra entrada ou saída de produto (Dicionário + Pilha + Tupla + Lista)."""
    label = "Entrada" if tipo == "ENTRADA" else "Saída"
    print(f"\n── Registrar {label} ──")
    nome = input("Nome do produto: ").strip().title()

    # 5.1 — Verificação de existência da chave no dicionário
    if nome not in estoque:
        print(f"❌ Produto '{nome}' não encontrado no estoque.")
        return

    try:
        quantidade = int(input("Quantidade: "))
        if quantidade <= 0:
            print("❌ A quantidade deve ser maior que zero.")
            return
    except ValueError:
        print("❌ Digite um número inteiro válido.")
        return

    # 5.1 — Acesso ao valor do dicionário pela chave
    qtd_anterior = estoque[nome]["quantidade"]

    if tipo == "SAÍDA":
        if quantidade > qtd_anterior:
            print(f"❌ Estoque insuficiente! Disponível: {qtd_anterior} unidades.")
            return
        # 5.1 — Modificação do valor no dicionário
        estoque[nome]["quantidade"] -= quantidade
    else:
        estoque[nome]["quantidade"] += quantidade

    # 5.3 — Pilha: empilha estado anterior (LIFO) para possível desfazer
    pilha_undo.append(("movimentacao", nome, qtd_anterior))

    # 5.3 — Tupla: registro imutável da movimentação
    registro = (nome, tipo, quantidade,
                datetime.now().strftime("%d/%m/%Y %H:%M"))

    # 5.3 — Lista: adiciona tupla ao histórico
    historico.append(registro)

    nova_qtd = estoque[nome]["quantidade"]
    print(f"✅ {tipo} de {quantidade} unidade(s) registrada para '{nome}'.")
    print(f"   Estoque: {qtd_anterior} → {nova_qtd}")

    if nova_qtd <= estoque[nome]["minimo"]:
        print(f"⚠️  ALERTA: '{nome}' atingiu o estoque mínimo! ({nova_qtd} un.)")


def desfazer_ultima():
    """Desfaz a última operação usando a pilha (LIFO)."""
    print("\n── Desfazer Última Operação ──")

    # 5.3 — Pilha: verifica se há itens empilhados
    if not pilha_undo:
        print("⚠️  Nenhuma operação para desfazer.")
        return

    # 5.3 — Pilha: pop() remove e retorna o último item empilhado (LIFO)
    tipo_op, nome, valor_anterior = pilha_undo.pop()

    if tipo_op == "cadastro":
        del estoque[nome]  # 5.1 — Remove chave do dicionário
        print(f"↩️  Cadastro de '{nome}' desfeito.")
    elif tipo_op == "movimentacao":
        # 5.1 — Restaura valor anterior no dicionário
        estoque[nome]["quantidade"] = valor_anterior
        print(f"↩️  Movimentação desfeita. '{nome}' restaurado para {valor_anterior} un.")


def consultar_estoque():
    """Exibe todos os produtos do estoque (Dicionário + Set)."""
    print("\n── Consultar Estoque ──")

    # 5.1 — Verifica se o dicionário está vazio
    if not estoque:
        print("Nenhum produto cadastrado.")
        return

    # 5.3 — Set: exibe categorias únicas ordenadas
    print(f"Categorias: {', '.join(sorted(categorias))}\n")
    print(f"{'Produto':<22} {'Categoria':<18} {'Qtd':>6} {'Mínimo':>8} {'Status'}")
    print("-" * 70)

    # 5.1 — Iteração pelo dicionário com .items()
    for nome, dados in sorted(estoque.items()):
        status = "⚠️ BAIXO" if dados["quantidade"] <= dados["minimo"] else "✅ OK"
        print(f"{nome:<22} {dados['categoria']:<18} "
              f"{dados['quantidade']:>6} {dados['minimo']:>8}   {status}")


def relatorio_por_categoria():
    """Agrupa produtos por categoria (Dicionário dentro de Dicionário)."""
    print("\n── Relatório por Categoria ──")

    if not estoque:
        print("Nenhum produto cadastrado.")
        return

    # 5.1 — Dicionário para agrupar resultados por categoria
    por_categoria = {}
    for nome, dados in estoque.items():
        cat = dados["categoria"]
        if cat not in por_categoria:
            por_categoria[cat] = []
        por_categoria[cat].append((nome, dados["quantidade"]))

    for cat, produtos in sorted(por_categoria.items()):
        total = sum(q for _, q in produtos)
        print(f"\n📦 {cat} (Total: {total} unidades)")
        for nome, qtd in produtos:
            print(f"     - {nome}: {qtd} un.")


def produtos_em_falta():
    """Identifica produtos críticos usando operações com Sets."""
    print("\n── Produtos em Falta ou Abaixo do Mínimo ──")

    if not estoque:
        print("Nenhum produto cadastrado.")
        return

    # 5.3 — Set por compreensão: produtos zerados
    em_falta = {nome for nome, d in estoque.items()
                if d["quantidade"] == 0}

    # 5.3 — Set por compreensão: produtos abaixo do mínimo
    abaixo_minimo = {nome for nome, d in estoque.items()
                     if 0 < d["quantidade"] <= d["minimo"]}

    if em_falta:
        print("🔴 SEM ESTOQUE:")
        for nome in sorted(em_falta):
            print(f"   - {nome}")
    else:
        print("🟢 Nenhum produto zerado.")

    if abaixo_minimo:
        print("\n🟡 ABAIXO DO MÍNIMO:")
        for nome in sorted(abaixo_minimo):
            print(f"   - {nome}: {estoque[nome]['quantidade']} un. "
                  f"(mín: {estoque[nome]['minimo']})")
    else:
        print("🟢 Nenhum produto abaixo do mínimo.")

    # 5.3 — Operação de união entre sets (|)
    criticos = em_falta | abaixo_minimo
    print(f"\nTotal de produtos críticos: {len(criticos)}")


def ver_historico():
    """Exibe o histórico de movimentações (Lista de Tuplas)."""
    print("\n── Histórico de Movimentações ──")

    # 5.3 — Lista: verifica se está vazia
    if not historico:
        print("Nenhuma movimentação registrada.")
        return

    print(f"{'#':<4} {'Produto':<22} {'Tipo':<20} {'Qtd':>5} {'Data/Hora'}")
    print("-" * 65)

    # 5.3 — Iteração na lista com enumerate
    for i, registro in enumerate(historico, 1):
        # 5.3 — Desempacotamento de tupla
        nome, tipo, qtd, data = registro
        print(f"{i:<4} {nome:<22} {tipo:<20} {qtd:>5}   {data}")


def popular_dados_exemplo():
    """Popula o sistema com dados de exemplo para testes."""
    exemplos = [
        ("Arroz 5kg",    "Alimentos",   50, 10),
        ("Feijão 1kg",   "Alimentos",   30,  8),
        ("Notebook",     "Eletrônicos",  5,  2),
        ("Mouse USB",    "Eletrônicos", 12,  3),
        ("Caderno 200f", "Papelaria",   20,  5),
    ]
    for nome, cat, qtd, minimo in exemplos:
        estoque[nome] = {"quantidade": qtd, "categoria": cat, "minimo": minimo}
        categorias.add(cat)
        historico.append((nome, "ENTRADA INICIAL", qtd,
                          datetime.now().strftime("%d/%m/%Y %H:%M")))
    print("✅ Dados de exemplo carregados com sucesso!")


# =============================================================
# MENU PRINCIPAL
# =============================================================

def exibir_menu():
    print("\n" + "=" * 45)
    print("        📦 SISTEMA DE ESTOQUE")
    print("=" * 45)
    print("  1. Cadastrar produto")
    print("  2. Registrar entrada")
    print("  3. Registrar saída")
    print("  4. Consultar estoque")
    print("  5. Relatório por categoria")
    print("  6. Produtos em falta / abaixo do mínimo")
    print("  7. Ver histórico de movimentações")
    print("  8. Desfazer última operação")
    print("  9. Carregar dados de exemplo")
    print("  0. Sair")
    print("=" * 45)
    return input("Escolha uma opção: ").strip()


def main():
    print("🚀 Bem-vindo ao Sistema de Estoque!")

    while True:
        opcao = exibir_menu()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            registrar_movimentacao("ENTRADA")
        elif opcao == "3":
            registrar_movimentacao("SAÍDA")
        elif opcao == "4":
            consultar_estoque()
        elif opcao == "5":
            relatorio_por_categoria()
        elif opcao == "6":
            produtos_em_falta()
        elif opcao == "7":
            ver_historico()
        elif opcao == "8":
            desfazer_ultima()
        elif opcao == "9":
            popular_dados_exemplo()
        elif opcao == "0":
            print("\n👋 Encerrando o sistema. Até logo!")
            break
        else:
            print("❌ Opção inválida! Escolha entre 0 e 9.")


main()
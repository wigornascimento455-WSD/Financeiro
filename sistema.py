#💰 Sistema Financeiro
#Autor: Wigor Nascimento
#Descrição um Sistema financeiro simples para conseguir controlar seus gastos e suas metas.

import json

gastos = []
metas = []

def salvar_dados():
    dados = {
        "gastos": gastos,
        "metas": metas
    }
    with open("dados.json", "w") as arquivo:
        json.dump(dados, arquivo)
    print("💾 Dados salvos!")

def carregar_dados():
    try:
        with open("dados.json", "r") as arquivo:
            dados = json.load(arquivo)
            gastos.extend(dados["gastos"])
            metas.extend(dados["metas"])
    except FileNotFoundError:
        pass

def menu():
    print("\n 📊 Sistema Financeiro:")
    print("1. adicionar gasto")
    print("2. ver gastos")
    print("3. ver resumo")
    print("4. criar meta")
    print("5. ver metas")
    print("6. abonar valor na meta")
    print("7. sair")

def adicionar_gasto():
    nome = input("Nome do gasto: ")
    valor = float(input("Valor (R$): "))

    categorias = ["Alimentação", "Transporte", "Lazer", "Saúde", "Educação", "Outros"]

    print("\nCategorias disponíveis:")
    for i, categoria in enumerate(categorias, 1):
        print(f"  {i}. {categoria}")

    opcao_cat = int(input("Escolha o número da categoria: "))
    categoria = categorias[opcao_cat - 1]

    novo_gasto = {
        "nome": nome,
        "valor": valor,
        "categoria": categoria
    }

    gastos.append(novo_gasto)
    print(f"✅ Gasto '{nome}' de R${valor:.2f} adicionado em '{categoria}'!")

def ver_gastos():
    if len (gastos) == 0:
        print(" nenhum gasto registrado.")
        return
    
    print("\n=== SEUS GASTOS ===")
    for gasto in gastos:
       print(f"- {gasto['nome']} | R${gasto['valor']:.2f} | {gasto['categoria']}")

def ver_resumo():
    if len(gastos) ==0:
        print("Nenhum gasto registrado. ")
        return
    
    total = 0
    for gasto in gastos:
        total += gasto["valor"]

    print(f"\n=== RESUMO FINANCEIRO ===")
    print(f"Total gasto: R${total:.2f}")
    print(f"quantidade de gastos: {len(gastos)}")

def criar_meta():
    nome = input("Nome da meta: ")
    valor_alvo = float(input("Valor alvo (R$): "))

    nova_meta = {
        "nome": nome,
        "valor_alvo": valor_alvo,
        "valor_atual": 0.0
    }

    metas.append(nova_meta)
    print(f"✅ Meta '{nome}' criada! Objetivo: R${valor_alvo:.2f}")

def ver_metas():
    if len(metas) == 0:
        print("nenhuma meta criada.")
        return
    
    print("\n=== SUAS METAS ===")
    for meta in metas:
        progresso = (meta["valor_atual"] / meta["valor_alvo"]) * 100
        preenchido = int ((progresso /100) * 20)
        barra = "█" * preenchido + "░" * (20 - preenchido)
        print(f"\n Meta: {meta['nome']}")
        print(f" Progresso: R${meta['valor_atual']:.2f} / R${meta['valor_alvo']:.2f}")
        print(f" [{barra}] {progresso:.1f}%")
def abonar_meta():
    if len(metas) == 0:
        print("Nenhuma meta criada ainda.")
        return

    ver_metas()

    opcao_meta = int(input("\nNúmero da meta que deseja abonar: ")) - 1
    meta = metas[opcao_meta]

    valor = float(input(f"Quanto deseja abonar em '{meta['nome']}': R$ "))

    meta["valor_atual"] += valor
    progresso = (meta["valor_atual"] / meta["valor_alvo"]) * 100

    preenchido = int((progresso / 100) * 20)
    barra = "█" * preenchido + "░" * (20 - preenchido)

    print(f"\n✅ R${valor:.2f} abonado em '{meta['nome']}'!")
    print(f"[{barra}] {progresso:.1f}%")

    if meta["valor_atual"] >= meta["valor_alvo"]:
        print("🎉 Parabéns! Meta concluída!")

carregar_dados()
        
while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_gasto()
    elif opcao == "2":
        ver_gastos()
    elif opcao == "3":
        ver_resumo()
    elif opcao == "4":
        criar_meta()
    elif opcao == "5":
        ver_metas()
    elif opcao == "6":
        abonar_meta()
    elif opcao == "7":
        salvar_dados()
        print("saindo do sistema.. até logo!")
        break
    else:
        print("Opção inválida!")
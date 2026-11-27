# Gerenciador de Tarefas Diárias Inteligente
lista_tarefas = [] # Esta lista vai guardar nossos dicionários de tarefas

print("--- BEM-VINDO AO SEU GERENCIADOR DE TAREFAS ---")

while True:
    # 1. Menu de Opções
    print("\nEscolha uma opção:")
    print("1 - Listar Tarefas")
    print("2 - Adicionar Nova Tarefa")
    print("3 - Concluir/Remover Tarefa")
    print("4 - Sair")
    
    opcao = input("Digite o número da opção desejada: ")
    
    # 2. Fluxo de Decisão
    if opcao == "1":
        print("\n===== SUAS TAREFAS =====")
        if not lista_tarefas:
            print("  Nenhuma tarefa cadastrada.")
        else:
            def definir_prioridade(tarefa):
                pesos = {"Alta": 1, "Media": 2, "Baixa": 3}
                return pesos.get(tarefa["prioridade"], 4)
            
            lista_tarefas.sort(key=definir_prioridade)
            
            for idx, tarefa in enumerate(lista_tarefas, start=1):
                print(f"{idx}. {tarefa['nome']} | Prioridade: {tarefa['prioridade']}")
        print("========================")
        
    elif opcao == "2":
        print("\n--- CADASTRAR NOVA TAREFA ---")
        nome = input("Digite o nome da tarefa: ")
        
        while True:
            prioridade = input("Digite a prioridade (Alta, Media, Baixa): ").strip().capitalize()
            if prioridade in ["Alta", "Media", "Baixa"]:
                break
            print("❌ Opção inválida! Digite exatamente: Alta, Media ou Baixa.")
        
        nova_tarefa = {
            "nome": nome,
            "prioridade": prioridade
        }
        
        lista_tarefas.append(nova_tarefa)
        print(f"✅ Tarefa '{nome}' adicionada com sucesso!")
        
    elif opcao == "3":
        print("\n--- CONCLUIR TAREFA ---")
        if not lista_tarefas:
            print("  Nenhuma tarefa para concluir.")
        else:
            for idx, tarefa in enumerate(lista_tarefas, start=1):
                print(f"{idx}. {tarefa['nome']} | Prioridade: {tarefa['prioridade']}")
            
            while True:
                try:
                    escolha = int(input("\nDigite o número da tarefa que deseja concluir: "))
                    if 1 <= escolha <= len(lista_tarefas):
                        tarefa_removida = lista_tarefas.pop(escolha - 1)
                        print(f"✅ Sucesso: Tarefa '{tarefa_removida['nome']}' concluída!")
                        break
                    else:
                        print(f"⚠️ Número inválido! Escolha um número entre 1 e {len(lista_tarefas)}.")
                except ValueError:
                    print("❌ Erro: Digite apenas números inteiros válidos.")
        
    elif opcao == "4":
        print("\nObrigado por usar o gerenciador! Até mais.")
        break
        
    else:
        print("❌ Opção inválida! Escolha um número de 1 a 4.")

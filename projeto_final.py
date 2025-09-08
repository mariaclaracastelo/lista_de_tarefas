def adicionar_tarefa(lista_de_tarefas, tarefa):
    """Adiciona nova tarefa a uma lista pré-existnte"""
    lista_de_tarefas.append(tarefa)
    print("--> Tarefa adicionada com sucesso!")
    return lista_de_tarefas

def listar_tarefas(lista_de_tarefas):
    """Exibe lista de tarefas numeradas"""
    print("-" * 50)
    print("Lista de Tarefas")
    print("-" * 50)
    n = 1
    if not lista_de_tarefas:
         print("Não há tarefa cadastrada.")
         return
    for n, (tarefa) in enumerate(lista_de_tarefas, start=1): 
        print(f"{n} - {tarefa}")
        n += 1

def deletar_tarefa(lista_de_tarefas, tarefa):
    """Deleta tarefa de uma lista pré-existente a partir do número dela"""
    if 1 <= indice <= len(lista_de_tarefas):
         removida = lista_de_tarefas.pop(indice - 1)
         print(f"Tarefa '{removida}' removida com sucesso!")
    else:
         print("Número inválido! Tente novamente.")
    return lista_de_tarefas

def exibir_menu():
        """Exibe menu com opções para usuário escolher"""
        print("-" * 50)
        print("Escolha uma opção:\n"
        "1 - Inserir nova tarefa\n"
        "2 - Listar tarefas\n"
        "3 - Deletar tarefa\n"
        "4 - Sair"
        )
        print("-" * 50)

# Inicialização de variáveis
lista_de_tarefas = []
continuar = True

# Cabeçalho do programa
print("Bem-vinde à sua Lista de Tarefas!")
print("-" * 50)
print('\n')

# Loop principal
while continuar: 
    exibir_menu()
    opcao = input("Insira o que deseja fazer:").strip()
    
    if opcao == "1":
        tarefa = input ('Insira uma nova tarefa:').strip()
        lista_de_tarefas = adicionar_tarefa(lista_de_tarefas, tarefa)
    elif opcao == "2":
        listar_tarefas(lista_de_tarefas)
    elif opcao == "3":
        # A validação verifica se o valor é numérico, se é menor do que o limite da lista e se é maior que 0
        tarefa = input('Insira o número da tarefa que deseja deletar: ').strip()
        if not tarefa.isnumeric():
                print("Número inválido! Tente novamente.")
                continue
        indice = int(tarefa)
        if indice > len(lista_de_tarefas):
            print ("Número inválido! Tente novamente.")
        elif int(tarefa) <= 0:
            print ("Número inválido! Tente novamente.")
            continue
        deletar_tarefa(lista_de_tarefas, tarefa)
    elif opcao == "4":
        continuar = False
    else:
        print("Opção inválida! Por favor, tente novamente.")
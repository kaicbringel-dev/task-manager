from time import sleep

def AdicionarTarefas(tarefas ,nome_tarefa):
    tarefa = {"nome": nome_tarefa , "completada": False}
    tarefas.append(tarefa)
    print(f'Tarefa Adicionada: {nome_tarefa}')
    return

def VerTarefas(tarefas):
    for indice, tarefa in enumerate(tarefas):
        status = "✅" if tarefa["completada"] else " " #Verificar se a tarefa já foi completada ou não
        print(f'{indice+1}. [{status}] {tarefa["nome"]}')
    return

def AtualizarTarefas(tarefas, indice, novo_nome):
    if indice-1 >= 0 and indice-1 < len(tarefas):
        tarefas[indice-1]["nome"] = novo_nome
        print(f'Nome da tarefa atualizada para: {novo_nome}')
    else:
        print('Digite um valor válido!')
    return

def CompletarTarefas(tarefas, indice):
    tarefas[indice-1]["completada"] = True
    print(f"Tarefa marcada como completada: {indice}")
    return

def DeletarTarefasCompletadas(tarefas):
    print("Tarefas completadas deletadas.")
    for tarefa in tarefas:
        if tarefa["completada"] == True:
            tarefas.remove(tarefa)
    return

#main
tarefas = list()
while True:
    print("""
Menu do Gerenciador de Lista de Tarefas: 
1. Adicionar Tarefa
2. Ver Tarefas
3. Atualizar Tarefas
4. Completar Tarefas
5. Deletar Tarefas Completadas
6. Sair""")
    
    resposta = int(input('Digite sua escolha: '))

    if resposta == 1:
        nome_tarefa = str(input('Digite o nome da tarefa que deseja adicionar: '))
        AdicionarTarefas(tarefas, nome_tarefa)
        sleep(1)

    elif resposta == 2:
        VerTarefas(tarefas)

    elif resposta == 3:
        VerTarefas(tarefas)
        indice = int(input('Digite o número da tarefa para atualizar o nome: '))
        novo_nome = str(input('Digite o novo nome da tarefa: '))
        AtualizarTarefas(tarefas, indice, novo_nome)

    elif resposta == 4:
        VerTarefas(tarefas)
        indice = int(input("Digite o número da tarefa para completar: "))
        CompletarTarefas(tarefas, indice)

    elif resposta == 5:
        DeletarTarefasCompletadas(tarefas)
        VerTarefas(tarefas)

    elif resposta == 6:
        break
lista = []

def add(lista, tarefa):
    lista.append(tarefa)


def listar(lista):
    for tarefas in lista:
        print (tarefas)

def apagar(lista):
        lista.pop()
  


add(lista, "nova tarefa")

apagar(lista)

listar(lista)
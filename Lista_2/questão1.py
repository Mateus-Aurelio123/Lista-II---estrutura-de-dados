# Para implementar uma Deque (fila de duas pontas) é mais eficiente implementar uma lista duplamente encadeada, pois essa estrutura facilita as operações de adição e remoção de itens em ambas as extremidades.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None # Ponteiro para o próximo nó
        self.prev = None # Ponteiro para o nó anterior
    
class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Verifica se a deque está vazio
    def is_empty(self):
        return self.size == 0
    
    # Adicionar um item no início da lista
    def appendleft(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    # Adicionar um item no fim da lista
    def append(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    
    # Remover um item do início da lista
    def popleft(self):
        if self.is_empty():
            raise ImportError("pop from an empty deque")
        
        removed_data = self.head.data
        if self.head == self.tail: # Se houver apenas um item
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self.size -= 1
        return removed_data
    
    # Remover um item do final da lista
    def pop(self):
        if self.is_empty():
            raise ImportError("pop from an empty deque")
        
        removed_data = self.tail.data
        if self.head == self.tail: 
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        self.size -= 1
        return removed_data
    
    # Método para imprimir a deque
    def __str__(self):
        if self.is_empty():
            return " []"
        
        itens = []
        current = self.head
        while current:
            itens.append(str(current.data))
            current = current.next
        return " [" + " <-> ".join(itens) + "]"
    

    # EXEMPLO DE USO
minha_deque = Deque()

print("Verificando se a Deque está vazia:", minha_deque.is_empty())

print("Adicionando elementos no início e no fim:")
minha_deque.append(10)      # Adiciona 10 no fim
minha_deque.appendleft(5)   # Adiciona 5 no início
minha_deque.append(15)      # Adiciona 15 no fim
minha_deque.appendleft(2)   # Adiciona 2 no início

print(f"Estado atual da Deque: {minha_deque}") # Saída: Deque: [2 <-> 5 <-> 10 <-> 15]
print(f"Tamanho da Deque: {minha_deque.size}")

print("\nRemovendo elementos de ambas as extremidades:")
removed_first = minha_deque.popleft()
print(f"Removido do início: {removed_first}")
print(f"Deque após remoção no início: {minha_deque}")

removed_last = minha_deque.pop()
print(f"Removido do fim: {removed_last}")
print(f"Deque após remoção no fim: {minha_deque}")

print(f"\nTamanho final da Deque: {minha_deque.size}")

    
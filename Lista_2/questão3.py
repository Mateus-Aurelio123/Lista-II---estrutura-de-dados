from collections import deque

class FilaCircular:
    def __init__(self, capacidade):
        """
        Inicializa a fila circular.

        Args:
            capacidade (int): O tamanho máximo da fila.
        """
        if not isinstance(capacidade, int) or capacidade <= 0:
            raise ValueError("A capacidade deve ser um número inteiro positivo.")
        self.fila = deque(maxlen=capacidade)

    def enqueue(self, elemento):
        """
        Adiciona um elemento à fila. Se a fila estiver cheia,
        o elemento mais antigo será substituído.

        Args:
            elemento: O elemento a ser adicionado.
        """
        self.fila.append(elemento)
        print(f"'{elemento}' foi adicionado à fila.")

    def dequeue(self):
        """
        Remove e retorna o elemento mais antigo da fila.
        
        Returns:
            O elemento removido, ou None se a fila estiver vazia.
        """
        if not self.fila:
            print("A fila está vazia. Nenhum elemento a ser removido.")
            return None
        
        elemento_removido = self.fila.popleft()
        print(f"'{elemento_removido}' foi removido da fila.")
        return elemento_removido

    def exibir_fila(self):
        """
        Exibe todos os elementos na fila, da frente para trás.
        """
        if not self.fila:
            print("A fila está vazia.")
            return
            
        print("Elementos na fila:", list(self.fila))

# --- Exemplo de uso ---
print("Criando uma fila circular com capacidade 3.")
fila_circular = FilaCircular(capacidade=3)

print("\nAdicionando elementos...")
fila_circular.enqueue("A")
fila_circular.enqueue("B")
fila_circular.enqueue("C")

print("\nVerificando a fila...")
fila_circular.exibir_fila()

print("\nAdicionando um novo elemento, que irá substituir o mais antigo ('A')...")
fila_circular.enqueue("D")

print("\nVerificando a fila novamente...")
fila_circular.exibir_fila()

print("\nRemovendo um elemento...")
fila_circular.dequeue()

print("\nVerificando a fila após a remoção...")
fila_circular.exibir_fila()

print("\nRemovendo outro elemento...")
fila_circular.dequeue()

print("\nVerificando a fila...")
fila_circular.exibir_fila()

print("\nRemovendo o último elemento...")
fila_circular.dequeue()

print("\nTentando remover de uma fila vazia...")
fila_circular.dequeue()

print("\nTentando exibir a fila vazia...")
fila_circular.exibir_fila()
from collections import deque
from dataclasses import dataclass
import time

# =====================================================
# IMPLEMENTAÇÃO 1 — PILHA USANDO collections.deque
# =====================================================

class StackDeque:
    """
    Implementa uma pilha (estrutura LIFO) usando collections.deque.
    A deque é altamente otimizada em C e permite inserções e remoções
    eficientes nas extremidades (O(1) por operação).
    """
    def __init__(self):
        # Cria uma deque vazia
        self._data = deque()

    def push(self, value):
        """
        Insere um novo elemento no topo da pilha.
        Equivale a empurrar o valor para o final da deque.
        """
        self._data.append(value)  # O(1)

    def pop(self):
        """
        Remove e retorna o elemento do topo da pilha.
        Caso a pilha esteja vazia, lança um erro.
        """
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()  # O(1)

    def peek(self):
        """
        Retorna o elemento do topo da pilha sem removê-lo.
        Se a pilha estiver vazia, retorna None.
        """
        return self._data[-1] if self._data else None

    def is_empty(self):
        """
        Verifica se a pilha está vazia.
        Retorna True se não houver elementos, False caso contrário.
        """
        return len(self._data) == 0

    def size(self):
        """
        Retorna o número de elementos presentes na pilha.
        """
        return len(self._data)

    def __repr__(self):
        """
        Retorna uma representação legível da pilha,
        mostrando todos os elementos contidos.
        """
        return f"StackDeque({list(self._data)})"


# =====================================================
# IMPLEMENTAÇÃO 2 — PILHA USANDO LISTA ENCADEADA
# =====================================================

@dataclass
class Node:
    """
    Representa um nó da lista encadeada.
    Cada nó contém:
    - value: o valor armazenado
    - next: referência para o próximo nó
    """
    value: any
    next: 'Node' = None


class StackLinkedList:
    """
    Implementa uma pilha usando lista encadeada simples.
    O topo da pilha é representado pelo início da lista (head).
    """
    def __init__(self):
        # Inicia a pilha vazia (sem nenhum nó)
        self.head = None
        self._size = 0

    def push(self, value):
        """
        Insere um novo elemento no topo da pilha.
        Cria um novo nó e faz ele apontar para o antigo topo.
        """
        node = Node(value, self.head)  # novo nó aponta para o topo atual
        self.head = node               # atualiza o topo
        self._size += 1                # incrementa o tamanho

    def pop(self):
        """
        Remove e retorna o elemento do topo da pilha.
        Se estiver vazia, lança um erro.
        """
        if self.head is None:
            raise IndexError("pop from empty stack")
        value = self.head.value        # pega o valor do nó do topo
        self.head = self.head.next     # move o topo para o próximo nó
        self._size -= 1
        return value

    def peek(self):
        """
        Retorna o valor do topo sem removê-lo.
        Retorna None se a pilha estiver vazia.
        """
        return None if self.head is None else self.head.value

    def is_empty(self):
        """
        Retorna True se a pilha estiver vazia, False caso contrário.
        """
        return self.head is None

    def size(self):
        """
        Retorna o número de elementos na pilha.
        """
        return self._size

    def __repr__(self):
        """
        Retorna uma string representando os elementos da pilha,
        do topo até a base.
        """
        values = []
        cur = self.head
        while cur:
            values.append(cur.value)
            cur = cur.next
        return f"StackLinkedList({values})"


# =====================================================
# TESTE DE FUNCIONAMENTO DAS DUAS PILHAS
# =====================================================

# Cria uma pilha de cada tipo
s_deque = StackDeque()
s_linked = StackLinkedList()

print("=== Teste de Operações ===")

# Inserções (push)
s_deque.push(10)
s_linked.push(10)
s_deque.push(20)
s_linked.push(20)
s_deque.push(30)
s_linked.push(30)

# Consulta do topo (peek)
print("Topo (deque):", s_deque.peek())
print("Topo (linked):", s_linked.peek())

# Remoções (pop)
print("Pop (deque):", s_deque.pop())
print("Pop (linked):", s_linked.pop())

# Consulta novamente o topo
print("Topo final (deque):", s_deque.peek())
print("Topo final (linked):", s_linked.peek())


# =====================================================
# BENCHMARK DE DESEMPENHO
# =====================================================

def benchmark(stack_class, n=100000):
    """
    Executa um teste de desempenho para uma classe de pilha.
    Realiza n inserções (push) e n remoções (pop),
    retornando o tempo total gasto em segundos.
    """
    stack = stack_class()
    start = time.perf_counter()
    # Insere n elementos
    for i in range(n):
        stack.push(i)
    # Remove n elementos
    for i in range(n):
        stack.pop()
    end = time.perf_counter()
    return end - start


print("\n=== Benchmark (100.000 push/pop) ===")
t1 = benchmark(StackDeque)
t2 = benchmark(StackLinkedList)

# Exibe os resultados de tempo
print(f"StackDeque: {t1:.4f} segundos")
print(f"StackLinkedList: {t2:.4f} segundos")

# Indica qual foi mais eficiente
if t1 < t2:
    print(f"\n✅ StackDeque foi mais rápida (≈ {t2/t1:.2f}x mais eficiente)")
else:
    print(f"\n✅ StackLinkedList foi mais rápida (≈ {t1/t2:.2f}x mais eficiente)")


# =====================================================
# DISCUSSÃO DOS RESULTADOS
# =====================================================

"""
Discussão:
-----------
- Ambas as pilhas oferecem complexidade teórica O(1) para push e pop.
- Entretanto, na prática o deque é muito mais eficiente.
- Motivos:
  • É implementado em C, portanto as operações são de baixo nível e muito rápidas.
  • Usa blocos contíguos de memória, aproveitando melhor o cache da CPU.
  • Evita a sobrecarga de criação de muitos objetos Python (como na lista encadeada).
- Já a lista encadeada é inteiramente em Python, com alocações frequentes de nós,
  e maior custo de acesso e gerenciamento de memória.
- Em geral, o deque é 5x a 10x mais rápido em testes reais.
"""

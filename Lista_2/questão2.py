from questão1 import Deque
# --- Nova função para remover duplicatas ---
def remover_duplicatas(fila: Deque):
    if fila.is_empty():
        return

    vistos = set()
    current = fila.head
    
    # Percorre a Deque
    while current:
        data = current.data
        if data in vistos:
            # Se o elemento já foi visto, remove o nó da Deque
            prev_node = current.prev
            next_node = current.next
            
            # Ajusta os ponteiros
            if prev_node:
                prev_node.next = next_node
            else:
                # Se for o 'head', o próximo nó se torna o novo 'head'
                fila.head = next_node
            
            if next_node:
                next_node.prev = prev_node
            else:
                # Se for o 'tail', o nó anterior se torna o novo 'tail'
                fila.tail = prev_node
            
            # Decrementa o tamanho da fila
            fila.size -= 1
        else:
            # Se for a primeira vez que o elemento é visto, adiciona ao conjunto
            vistos.add(data)
        
        # Move para o próximo nó na Deque (mesmo que o nó atual tenha sido removido)
        current = current.next

# --- Exemplo de uso ---
minha_deque = Deque()

# Adicionando elementos com duplicatas
minha_deque.append(10)
minha_deque.appendleft(5)
minha_deque.append(10)      # Duplicata
minha_deque.appendleft(2)
minha_deque.append(15)
minha_deque.append(5)       # Duplicata
minha_deque.appendleft(10)  # Duplicata

print("-" * 30)
print("Deque original (com duplicatas):")
print(minha_deque)
print(f"Tamanho original: {minha_deque.size}")

print("\nRemovendo duplicatas...")
remover_duplicatas(minha_deque)

print("Deque após a remoção de duplicatas:")
print(minha_deque)
print(f"Tamanho final: {minha_deque.size}")
def inverter_pilha(pilha):
    pilha_auxiliar = []
    
    # Transfere todos os elementos da pilha original para a auxiliar
    while pilha:
        pilha_auxiliar.append(pilha.pop())
    
    # A pilha_auxiliar já está invertida, então retornamos ela mesma
    return pilha_auxiliar

# Exemplo de uso e teste
if __name__ == "__main__":
    pilha1 = [1, 2, 3, 4, 5]
    print("Pilha original:", pilha1)
    resultado1 = inverter_pilha(pilha1.copy())
    print("Pilha invertida:", resultado1)
    
    
        
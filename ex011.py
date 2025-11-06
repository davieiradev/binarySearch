
def pesquisa_binaria(vetor, valor):

    esquerda, direita = 0, len(vetor) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if vetor[meio] == valor:
            return meio
        elif vetor[meio] < valor:
            esquerda = meio + 1
        else:
            direita = meio - 1

    return -1

def main():

    A = [0] * 15

    print("Digite 15 números inteiros para o vetor A:")
    for i in range(15):
        A[i] = int(input(f"Elemento {i+1}: "))

    A.sort()

    valor_pesquisa = int(input("Digite o valor a ser pesquisado: "))

    resultado = pesquisa_binaria(A, valor_pesquisa)

    if resultado != -1:
        print(f"O valor {valor_pesquisa} foi encontrado na posição {resultado}.")
    else:
        print(f"O valor {valor_pesquisa} não foi encontrado no vetor A.")

if __name__ == "__main__":
    main()





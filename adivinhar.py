import random

def main():
    print('Jogo de adivinhação')

    contador = 0
    chutes = 10
    n_sorteado = random.randint(1, 100)
    numero = int(input('Insira um número: '))

    while (numero != n_sorteado) and (chutes > 0):
        
        contador += 1

        chutes -= 1

        print('Número errado.')
        print(f'Você possui mais {chutes} chutes.')

        if numero > n_sorteado:
            print('Palpite: o número sorteado é menor.')
        else:
            print('Palpite: o número sorteado é maior.')


        numero = int(input('Insira outro número: '))
    

    if chutes == 0:
        print('Você perdeu.')
        print(f'Número sorteado: {n_sorteado}.')
    else:
        print('Parabéns, você ganhou.')
        print(f'QUantidade de tentativas: {contador}.')
    



main()
import random

num_sorteado = random.randint(1,15)

def get_input():
    while True:
        try:
            num_usuario = int(input("Informe o número para o sorteio: "))
        except ValueError as err:
            print("Valor inválido!")
            #continue é usado para ir para a próxima iteração do laço
            continue

        if 1 <= num_usuario <= 15:
            break

        print("Valor inválido! O valor deve ser entre 1 e 15")

def check_numbers(sorteio, usuario):
    if usuario < sorteio:
        print("O número informado é menor que o número sorteado")
        return False
    elif usuario > sorteio:
        print("O número informado é maior que o número sorteado")
        return False
    else:
        print("Você acertou o número sorteado, parabéns!")
        return True
    
for i in range(3):
    
    num_usuario = get_input()

    if check_numbers(usuario=num_usuario, sorteio=num_sorteado):
        break  
else:
    print("Suas tentativas acabaram!")    

print("O número sorteado era",num_sorteado)
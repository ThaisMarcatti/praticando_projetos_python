## PRATICANDO PYTHON ## 

# PROJETO 1 --> CALCULANDO A GORGETA EM UM RESTAURANTE 

def calcular_gorgeta(valor_conta, percentual_gorgeta):
    gorgeta = valor_conta * (percentual_gorgeta / 100)
    valor_total = valor_conta + gorgeta 
    return valor_total, gorgeta
try:
    valor_conta = float(input('Digite o valor da conta: R$ ')) 
    percentual_gorgeta = float(input('Digite o percentual da gorgeta: ')) 
except ValueError:
    print('Erro: Por favor, digite valores numéricos válidos.')
    exit()

valor_total, gorgeta = calcular_gorgeta(valor_conta, percentual_gorgeta)

print(f'Valor da conta: R$ {valor_conta:.2f}')
print(f'Gorjeta: R$ {gorgeta:.2f}')
print(f'Valor total: R$ {valor_total:.2f}') 


# # PROJETO 2 --> VALIDANDO UM CPF 

def validar_cpf(cpf):
    
    if not cpf.isdigit():
        return 'ERRO: O CPF deve conter apenas números.'
    if len(cpf) != 11:
        return 'ERRO: O CPF deve conter 11 dígitos.'
    else:
        return 'CPF válido.'

cpf = input('Digite seu CPF (sem pontos ou traços): ')    
print(validar_cpf(cpf)) 

#PROJETO 3 --> CONTAGEM DE VOGAIS EM UM TEXTO

def contar_vogais(texto):
    vogais = 'AEIOUaeiou'
    contador = 0
    for letra in texto:
        if letra in vogais:
            contador += 1
    return contador

texto = input('Digite um texto: ')
print(f'O número de vogais no texto é: {contar_vogais(texto)}')

#PROJETO 4 --> IDENTIFICANDO PALAVRAS MAIS LONGAS EM UM TEXTO

def identificar_palavras_longas(texto):
    palavras = texto.split()
    palavras_longas = [palavra for palavra in palavras if len(palavra) > 10]
    return palavras_longas
   
texto = input('Digite um texto: ')
palavras_longas = identificar_palavras_longas(texto)
if palavras_longas:
        print(f'Palavras longas encontradas: {palavras_longas}')
else:
        print('Nenhuma palavra longa foi encontrada no texto.') 


#PROJETO 5 --> GERADOR DE SENHA SEGURA

import random

def gerar_senha():
    maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    minusculas = 'abcdefghijklmnopqrstuvwxyz'
    numeros = '0123456789'
    especiais = '!@#$%&*' 

    senha = [
        random.choice(maiusculas),
        random.choice(minusculas),
        random.choice(numeros),
        random.choice(especiais)
    ]

    todos_caracteres = maiusculas + minusculas + numeros + especiais
    senha.extend(random.choices(todos_caracteres, k=8))
    random.shuffle(senha)
    return ''.join(senha)

print(f'Senha gerada: {gerar_senha()}') 

# PROJETO 6 --> PEDRA, PAPEL E TESOURA

import random

def jogar_pedra_papel_tesoura():
    opcoes = ['pedra', 'papel', 'tesoura']
    escolha_usuario = input('Escolha pedra, papel ou tesoura: ').lower()
    if escolha_usuario not in opcoes:
        print('Opção inválida. Por favor, escolha pedra, papel ou tesoura.')
        return

    escolha_computador = random.choice(opcoes)
    print(f'Computador escolheu: {escolha_computador}')

    if escolha_usuario == escolha_computador:
        print('Empate!')
    elif (escolha_usuario == 'pedra' and escolha_computador == 'tesoura') or (escolha_usuario == 'papel' and escolha_computador == 'pedra') or (escolha_usuario == 'tesoura' and escolha_computador == 'papel'):
        print('Você venceu!')
    else:
        print('Computador venceu!')    

jogar_pedra_papel_tesoura()

#PROJETO 7 --> JOGO DE ADIVINHAR O NÚMERO

import random 

def adivinhar_numero():

    #preciso usar o isdigit para verificar se foi digitado só números 
    numero_secreto = random.randint(1, 100)
    while True:
        try:

            palpite = int(input('Digite um número entre 1 e 100: '))


            if not 1 <= palpite <= 100:
                raise ValueError('Erro: O número deve estar entre 1 e 100.')    
           
            if palpite < numero_secreto:
                print(f'Muito baixo!Tente um número maior: {palpite}.')
            elif palpite > numero_secreto:
                print(f'Muito alto! Tente um número menor: {palpite}.')
            else:
                print(f'Parabéns! Você acertou o número secreto!: {numero_secreto}.')
                break
        except ValueError as e:
            print(f'Entrada inválida: {e}, digite um número válido.')

adivinhar_numero()

# PROJETO 8 --> CALCULADORA COM TRATAMENTO DE ERROS

def calculadora():
    try:
        num1 = float(input('Digite o primeiro número: '))
        operador = input('Digite o operador (+, -, *, /): ')
        num2 = float(input('Digite o segundo número: '))

        if operador == '+':
            resultado = num1 + num2
        elif operador == '-':
            resultado = num1 - num2
        elif operador == '*':
            resultado = num1 * num2
        elif operador == '/':
            if num2 == 0:
                raise ZeroDivisionError('Erro: Divisão por zero não é permitida.')
            resultado = num1 / num2
        else:
            raise ValueError('Erro: Operador inválido. Use +, -, * ou /.')
        
        print(f'O resultado de {num1} {operador} {num2} é: {resultado}')
    except ValueError as e:
        print(f'Entrada inválida: {e}')
    except ZeroDivisionError as e:
        print(e)

calculadora()

# PROJETO 9 --> GERENCIADOR DE TAREFAS

def gerenciador_tarefas():
    tarefas = []
    
    while True:
        print('\nGerenciador de Tarefas')
        print('1. Adicionar tarefa')
        print('2. Visualizar tarefas')
        print('3. Remover tarefa')
        print('4. Sair')

        escolha = input('Escolha uma opção: \n')
        
        if escolha == '1':
            tarefa = input('Digite a tarefa a ser adicionada: ').strip()
            if tarefa:
                tarefas.append(tarefa)
                print(f'Tarefa "{tarefa}" adicionada.')
            else:
                print('Tarefa não pode estar vazia.')

        elif escolha == '2':
            if tarefas:
                print('Tarefas:')
                for idx, tarefa in enumerate(tarefas, 1):
                    print(f'{idx}. {tarefa}')
            else:
                print('Nenhuma tarefa cadastrada.')
        
        elif escolha == '3':
            if tarefas:
                try:
                    numero_tarefa = int(input('Digite o número da tarefa a ser removida: '))
                    if 1 <= numero_tarefa <= len(tarefas):
                        tarefa_removida = tarefas.pop(numero_tarefa - 1)
                        print(f'Tarefa "{tarefa_removida}" removida.')
                    else:
                        print('Número de tarefa inválido.')
                except ValueError:
                    print('Entrada inválida. Por favor, digite um número válido.')
            else:
                print('Nenhuma tarefa para remover.')
        
        elif escolha == '4':
            print('Saindo do gerenciador de tarefas. Até mais!')
            break
       
        else:
            print('\nOpção inválida. Por favor, escolha uma opção válida.')

gerenciador_tarefas() 
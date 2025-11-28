#elif: é como se fosse um "mas então..." Se a nota não é maior ou igual a 8, mas então é maior ou igual a 5, printa isso

# nota = float(input('Qual a nota do aluno? '))

# if nota >= 8:
#     print('ALUNO APROVADO')
# elif nota >= 5:
#     print ('ALUNO EM RECUPERAÇÃO')
# else:
#     print('ALUNO REPROVADO')

#exercicio 2
num = float(input('Digite qulquer número: '))

match num:
    case n if n == 0:
        print(f'{n} é un número neutro')
    case n if n < 0:
        print(f'{n} é um número negativo')
    case n if n > 0:
        print(f'{n} é um número positivo')


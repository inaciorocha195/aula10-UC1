import pandas as pd 
cargos = []
salarios = []

qtde = int(input('Quer cadastrar quantos cargos? '))

for i in range(qtde):
    print(f'Cadastro nº {i+1}')
    cargo = input('Cargo: ')
    salario = float(input('Salário: '))
    cargos.append(cargo)
    salarios.append(salario)
dados = {
    'cargos':cargos, 'salarios':salarios
}
dados_bi = pd.DataFrame(dados)
print(dados_bi)
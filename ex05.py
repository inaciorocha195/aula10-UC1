'''import pandas as pd

df = pd.read_csv('material pandas\ClassicDisco.csv')

#print(df.head(30))
#print(df.tail(30))

#filtro = df[df['Artist']=='Aretha Franklin']
filtro = df[df['Year']>=1980]

print(filtro)'''

'''import pandas as pd

print("Pandas carregado com sucesso!")
print(pd.__version__)'''


import pandas as pd

dados = {
    "Nome": ["Ana", "Bruno", "Carlos"],
    "Idade": [25, 30, 22]
}

df = pd.DataFrame(dados)
print(df)
import pandas as pd

df = pd.read_csv('material pandas\ClassicDisco.csv')

filtro = df['Artist']

print(filtro)
#Track, Year, Album
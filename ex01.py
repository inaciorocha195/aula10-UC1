import pandas as pd

dados = {
    'cargos':["Assistente", "Analista", "Gerente", "Diretor"], 
    'salários': [1000, 2000, 3000, 4000]
    }
dados_bi = pd.DataFrame(dados)
print(dados_bi)
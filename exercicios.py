def numeros_imapares(lista):
    return[num for num in lista if num % 2 !=0]
print(numeros_imapares([1,2,3,4,5,6,7,8,9,10])) 

def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def numeros_primos(lista):
    return [num for num in lista if eh_primo(num)]

# Exemplo
print(numeros_primos([2, 3, 4, 5, 10, 11]))  # [2, 3, 5, 11]

def elementos_unicos(lista1, lista2):
    return list(set(lista1) ^ set(lista2))  # operador XOR em conjuntos

# Exemplo
print(elementos_unicos([1, 2, 3], [3, 4, 5]))  # [1, 2, 4, 5]


def segundo_maior(lista):
    lista_unica = list(set(lista)) 
    lista_unica.sort(reverse=True)
    return lista_unica[1] if len(lista_unica) > 1 else None


print(segundo_maior([10, 20, 4, 20, 15]))  # 15

def ordenar_por_nome(lista):
    return sorted(lista, key=lambda x: x[0])

# Exemplo
pessoas = [("Carlos", 30), ("Ana", 25), ("Bruno", 28)]
print(ordenar_por_nome(pessoas))
# [('Ana', 25), ('Bruno', 28), ('Carlos', 30)]


import pandas as pd

df = pd.DataFrame({"valores": [10, 12, 13, 15, 100]})
media = df["valores"].mean()
desvio = df["valores"].std()

outliers = df[(df["valores"] < media - 3*desvio) | (df["valores"] > media + 3*desvio)]
print(outliers)


import pandas as pd

df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df2 = pd.DataFrame({"A": [5, 6], "C": [7, 8]})


df_linhas = pd.concat([df1, df2], axis=0)


df_colunas = pd.concat([df1, df2], axis=1)

print(df_linhas)
print(df_colunas)

import pandas as pd

df = pd.read_csv("cleaned_data.csv")
print(df.head())  



# Selecionar coluna
print(df["model"])

# Filtrar linhas (idade > 25)
print(df[df["price"] > 25])


import pandas as pd
import numpy as np

df = pd.DataFrame({"A": [1, np.nan, 3], "B": [4, 5, np.nan]})

# Remover linhas com NaN
print(df.dropna())

# Substituir NaN pela média
print(df.fillna(df.mean()))

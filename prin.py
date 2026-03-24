import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset_clientes_funcoes_mineracao.csv")


def mediana(lista):
    lista_ordenada = sorted(lista)
    n = len(lista_ordenada)
    meio = n // 2

    if n % 2 == 1:
        return lista_ordenada[meio]
    else:
        return (lista_ordenada[meio - 1] + lista_ordenada[meio]) / 2



def contar_categorias(lista):
    contagem = {}

    for item in lista:
        if item in contagem:
            contagem[item] += 1
        else:
            contagem[item] = 1

    return contagem



def gerar_boxplot(dados, nome_coluna="Dados"):
    plt.figure()
    plt.boxplot(dados, patch_artist=True)
    plt.title(f"Boxplot - {nome_coluna}")
    plt.ylabel(nome_coluna)
    plt.grid(True)
    plt.show()


def somar_por_categoria(categorias, valores):
    soma = {}

    for i in range(len(categorias)):
        cat = categorias[i]
        val = valores[i]

        if cat in soma:
            soma[cat] += val
        else:
            soma[cat] = val

   
    for cat in soma:
        soma[cat] = round(soma[cat], 2)

    return soma

#valor gasto 
# (criei uma funçao , tinha jeito mais facil!?!!, mas quis fazer!! tava sem nada pra fazer kkkkkk)
resultado = somar_por_categoria(df["canal_compra"], df["valor_total_gasto"])
print(resultado)



#ticket médio
df["ticket_medio"] = df["valor_total_gasto"] / df["quantidade_compras"]

resultado = df.groupby("cidade")["ticket_medio"].mean()

maior_cidade = resultado.idxmax()
maior_valor = resultado.max()

print("Cidade com maior ticket médio:", maior_cidade)
print("Ticket médio:", round(maior_valor, 2))


#outliers se houver
colunas = [
    "idade",
    "quantidade_compras",
    "desconto_percentual",
    "valor_total_gasto",
    "avaliacao_cliente",
    "tempo_entrega_dias",
    "ticket_medio"
]

for coluna in colunas:
    gerar_boxplot(df[coluna], coluna)
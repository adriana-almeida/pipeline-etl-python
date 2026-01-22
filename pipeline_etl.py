import pandas as pd

# EXTRACT

df = pd.read_csv("clientes.csv")
print("Dados originais:")
print(df)


# TRANSFORM

def gerar_mensagem(nome, saldo):
    if saldo > 3000:
        return f"{nome}, você é cliente premium! Invista para multiplicar seu patrimônio."
    elif saldo > 500:
        return f"{nome}, investir é o próximo passo para sua segurança financeira."
    else:
        return f"{nome}, mesmo com pouco já é possível começar a investir."

df["mensagem"] = df.apply(lambda row: gerar_mensagem(row["nome"], row["saldo"]), axis=1)

print("\nDados transformados:")
print(df)


# LOAD

df.to_csv("clientes_com_mensagens.csv", index=False)
print("\nArquivo 'clientes_com_mensagens.csv' gerado com sucesso!")

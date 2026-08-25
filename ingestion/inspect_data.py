import pandas as pd

df = pd.read_csv("data/Preços semestrais - AUTOMOTIVOS_2026.01.csv", sep=";")

print("\nCOLUNAS:")
print(df.columns.tolist())

print("\nPRIMEIRAS LINHAS:")
print(df.head())

print("\nTIPOS:")
print(df.dtypes)

print("\nDIMENSÕES:")
print(f"Linhas: {len(df)}")
print(f"Colunas: {len(df.columns)}")

print("\nVALORES NULOS:")
print(df.isnull().sum())

print("\nPRODUTOS:")
print(df["Produto"].value_counts())

print("\nESTADOS:")
print(df["Estado - Sigla"].value_counts())

print("\nPERÍODO:")
print(df["Data da Coleta"].min())
print(df["Data da Coleta"].max())

print("\nDUPLICATAS:")
print(df.duplicated().sum())


chave = [
    "CNPJ da Revenda",
    "Produto",
    "Data da Coleta"
]

print("\nDUPLICATAS POR POSTO + PRODUTO + DATA:")

duplicados_chave = df.duplicated(
    subset=chave,
    keep=False
)

print(f"Registros envolvidos: {duplicados_chave.sum()}")

print("\nVALORES DE VENDA:")
print(df["Valor de Venda"].head(20).to_string(index=False))

print("\nVALORES DE COMPRA:")
print(df["Valor de Compra"].notna().sum())

print("\nVALORES DE COMPRA - AMOSTRA:")
print(df["Valor de Compra"].head(20).to_string(index=False))

print("\nVALORES DE COMPRA - VALORES ÚNICOS:")
print(df["Valor de Compra"].value_counts(dropna=False).head(10))
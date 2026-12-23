"""Consolida as planilhas de vendas das lojas (dados fictícios)."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent

tabelas = [pd.read_csv(arq).assign(loja=arq.stem) for arq in sorted((BASE / "dados").glob("*.csv"))]
vendas = pd.concat(tabelas, ignore_index=True)
vendas["produto"] = vendas["produto"].str.strip().str.title()

# Linhas suspeitas vão para revisão humana em vez de sumirem sem aviso
incompletas = vendas["quantidade"].isna()
# Duas vendas iguais podem ser legítimas, por isso só são sinalizadas
repetidas = vendas.duplicated(keep=False)
vendas[incompletas | repetidas].to_csv(BASE / "revisar.csv", index=False)

validas = vendas[~incompletas].copy()
validas["total"] = validas["quantidade"] * validas["preco_unitario"]
resumo = validas.groupby(["loja", "produto"], as_index=False)["total"].sum()
resumo.to_csv(BASE / "resumo.csv", index=False)

print(resumo.to_string(index=False))
print(f"\nLinhas para revisar: {(incompletas | repetidas).sum()} (veja revisar.csv)")

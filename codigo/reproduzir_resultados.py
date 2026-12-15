"""Reprodução descritiva do artigo.
Execute a partir da raiz do repositório:
    python codigo/reproduzir_resultados.py
Requisitos: pandas e matplotlib.
Não estima modelos causais ou preditivos.
"""
from pathlib import Path
import re
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "dados" / "base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv"
OUT = ROOT / "resultados_reproduzidos"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(BASE)
required = {"ano", "indicador", "valor", "unidade", "fonte"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Colunas ausentes: {sorted(missing)}")
if df.duplicated(["ano", "indicador"]).any():
    raise ValueError("A base contém duplicações de indicador-ano.")

print("Dimensão:", df.shape)
print("Indicadores:", df["indicador"].nunique())
print("Valores ausentes:", int(df.isna().sum().sum()))
print("Duplicações indicador-ano:", int(df.duplicated(["ano", "indicador"]).sum()))

rows = []
for indicador, grupo in df.groupby("indicador"):
    grupo = grupo.sort_values("ano")
    inicial, final = grupo.iloc[0], grupo.iloc[-1]
    delta = float(final["valor"] - inicial["valor"])
    relativo = delta / float(inicial["valor"]) * 100 if inicial["valor"] else None
    maior = grupo.loc[grupo["valor"].idxmax()]
    rows.append({
        "indicador": indicador, "n": len(grupo),
        "ano_inicial": int(inicial["ano"]), "valor_inicial": float(inicial["valor"]),
        "ano_maior_valor": int(maior["ano"]), "maior_valor": float(maior["valor"]),
        "ano_final": int(final["ano"]), "valor_final": float(final["valor"]),
        "variacao_absoluta": delta, "variacao_relativa_pct": relativo,
    })
resumo = pd.DataFrame(rows)
resumo.to_csv(OUT / "resumo_variacoes.csv", index=False, encoding="utf-8-sig")
print(resumo.to_string(index=False))

def safe_name(value):
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")

for indicador, grupo in df.groupby("indicador"):
    grupo = grupo.sort_values("ano")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    if len(grupo) < 6:
        ax.bar(grupo["ano"].astype(str), grupo["valor"])
    elif "Gini" in indicador:
        # Três segmentos: primeiras visitas antes de 2020, quintas visitas,
        # e primeiras visitas a partir de 2023. Não ligar 2019 a 2023.
        primeira_pre = grupo[grupo["ano"].between(2012, 2019)]
        quinta = grupo[grupo["ano"].between(2020, 2022)]
        primeira_pos = grupo[grupo["ano"].between(2023, 2024)]
        ax.plot(primeira_pre["ano"], primeira_pre["valor"], marker="o", label="Primeiras visitas (2012–2019)")
        ax.plot(quinta["ano"], quinta["valor"], marker="o", label="Quintas visitas (2020–2022)")
        ax.plot(primeira_pos["ano"], primeira_pos["valor"], marker="o", label="Primeiras visitas (2023–2024)")
        ax.legend(fontsize=8)
    else:
        ax.plot(grupo["ano"], grupo["valor"], marker="o")
        ax.set_xticks(grupo["ano"])
    ax.set_title(indicador)
    ax.set_xlabel("Ano")
    ax.set_ylabel(grupo["unidade"].iloc[0])
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / f"{safe_name(indicador)}.png", dpi=180)
    plt.close(fig)

print("Resultados salvos em:", OUT.resolve())

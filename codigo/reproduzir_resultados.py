"""
Reprodução descritiva do artigo: pobreza e transferências sociais no Brasil.
Execute a partir da raiz do repositório:
    python codigo/reproduzir_resultados.py
Requisitos: pandas, matplotlib
Entrada: dados/base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv
Saídas: resultados_reproduzidos/resumo_variacoes.csv e gráficos PNG.
Não estima modelos causais ou preditivos.
"""
from pathlib import Path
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

print("Dimensão:", df.shape)
print("Valores ausentes:", int(df.isna().sum().sum()))
print("Duplicações indicador-ano:", int(df.duplicated(["ano", "indicador"]).sum()))
if df.duplicated(["ano", "indicador"]).any():
    raise ValueError("Há duplicações de indicador-ano.")

rows = []
for indicador, grupo in df.groupby("indicador"):
    grupo = grupo.sort_values("ano")
    inicial, final = grupo.iloc[0], grupo.iloc[-1]
    delta = float(final["valor"] - inicial["valor"])
    relativo = (delta / float(inicial["valor"]) * 100) if inicial["valor"] != 0 else None
    rows.append({
        "indicador": indicador,
        "ano_inicial": int(inicial["ano"]),
        "valor_inicial": float(inicial["valor"]),
        "ano_final": int(final["ano"]),
        "valor_final": float(final["valor"]),
        "variacao_absoluta": delta,
        "variacao_relativa_pct": relativo,
        "n": len(grupo),
    })
resumo = pd.DataFrame(rows)
resumo.to_csv(OUT / "resumo_variacoes.csv", index=False, encoding="utf-8-sig")
print(resumo.to_string(index=False))

for indicador, grupo in df.groupby("indicador"):
    grupo = grupo.sort_values("ano")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(grupo["ano"], grupo["valor"], marker="o")
    ax.set_title(indicador)
    ax.set_xlabel("Ano")
    ax.set_ylabel(grupo["unidade"].iloc[0])
    ax.set_xticks(grupo["ano"])
    ax.grid(True, alpha=0.25)
    for x, y in zip(grupo["ano"], grupo["valor"]):
        ax.annotate(f"{y:g}", (x, y), xytext=(0, 6),
                    textcoords="offset points", ha="center", fontsize=8)
    fig.tight_layout()
    safe = "".join(c if c.isalnum() else "_" for c in indicador).strip("_")
    fig.savefig(OUT / f"{safe}.png", dpi=180)
    plt.close(fig)

a = df[df["indicador"] == "Índice de Gini — com benefícios"].sort_values("ano")
b = df[df["indicador"] == "Índice de Gini — sem benefícios"].sort_values("ano")
if len(a) and len(b):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(a["ano"], a["valor"], marker="o", label="Com benefícios")
    ax.plot(b["ano"], b["valor"], marker="o", label="Sem benefícios (simulação)")
    ax.set_title("Índice de Gini: com e sem benefícios")
    ax.set_xlabel("Ano")
    ax.set_ylabel("Índice")
    ax.set_xticks(a["ano"])
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "comparacao_gini.png", dpi=180)
    plt.close(fig)

print(f"Arquivos salvos em: {OUT.resolve()}")

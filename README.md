# Pobreza monetária e transferências sociais no Brasil (2012–2024)

**Autor:** Caio Miranda Santos  
**Instituição:** Universidade Federal de Juiz de Fora (UFJF)

## Sobre o projeto

Este repositório reúne os materiais do artigo acadêmico **“Pobreza monetária e transferências sociais no Brasil: uma análise descritiva entre 2012 e 2024”**. O estudo descreve indicadores agregados de pobreza monetária, extrema pobreza, desigualdade de renda, participação de programas sociais na renda total e rendimento domiciliar per capita.

**Pergunta de pesquisa:** Como evoluíram os indicadores de pobreza monetária e desigualdade de renda no Brasil entre 2012 e 2024 e o que os indicadores agregados revelam sobre a participação das transferências sociais na distribuição de renda?

## Organização do repositório

- `artigo/artigo_completo.md`: versão integral em Markdown, para leitura direta no GitHub.
- `dados/base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv`: base principal.
- `dados/documentacao_fontes_indicadores_corrigida.csv`: dicionário e registro das fontes.
- `documentacao/relatorio_auditoria_documental_etapa3.csv`: relatório de auditoria documental.
- `notebooks/analise_descritiva_pobreza_transferencias.ipynb`: notebook Jupyter.
- `codigo/reproduzir_resultados.py`: script Python.
- `figuras/`: gráficos em SVG, visualizáveis diretamente pelo GitHub.

## Método e escopo

- Pesquisa quantitativa, documental, descritiva e exploratória.
- Utiliza estatísticas públicas agregadas do IBGE; não utiliza microdados nem registros individuais.
- Não estima efeitos causais, não realiza previsões e não utiliza modelos econométricos ou de aprendizado de máquina no artigo final.
- Não interpola nem extrapola anos sem observações.
- A cobertura temporal varia entre indicadores; cada série deve ser interpretada conforme seus anos, conceitos, universos e unidades.
- O Gini “sem benefícios” é um cenário simulado/contrafactual indicado pela fonte, não um valor observado nem uma estimativa causal produzida neste trabalho.
- A participação de programas sociais na renda total não equivale à parcela recebida especificamente pelas famílias mais pobres.

## Gráficos

- [Pobreza monetária](figuras/pobreza.svg)
- [Extrema pobreza](figuras/extrema_pobreza.svg)
- [Gini com e sem benefícios](figuras/gini.svg)
- [Participação dos programas sociais](figuras/programas_sociais.svg)
- [Rendimento médio domiciliar per capita](figuras/rendimento_medio.svg)

## Fontes

Os arquivos CSV registram as fontes, unidades, recortes e ressalvas de cada indicador. As principais referências institucionais são as publicações da Síntese de Indicadores Sociais e da PNAD Contínua do IBGE.

- IBGE — [Síntese de Indicadores Sociais](https://www.ibge.gov.br/estatisticas/sociais/populacao/9221-sintese-de-indicadores-sociais.html)
- IBGE — [PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/17270-pnad-continua.html)
- [Portal do IBGE](https://www.ibge.gov.br/)

## Como reproduzir

### Notebook (Google Colab ou Jupyter)

1. Abra `notebooks/analise_descritiva_pobreza_transferencias.ipynb`.
2. Disponibilize os dois CSVs da pasta `dados/` no ambiente de execução.
3. Execute as células na ordem. O notebook utiliza `pandas` e `matplotlib` para conferir a base, calcular estatísticas descritivas e gerar gráficos.

### Script local

Requisitos: Python 3.10 ou superior, `pandas` e `matplotlib`.

```bash
pip install pandas matplotlib
python codigo/reproduzir_resultados.py
```

Execute o comando a partir da raiz do repositório. O script grava tabelas e gráficos derivados em uma pasta de resultados. A análise é exclusivamente descritiva.

## Limitações e cuidados de interpretação

1. A cobertura temporal varia entre indicadores; as comparações são feitas apenas entre observações disponíveis.
2. Diferenças de visita da PNAD e de definições estatísticas devem ser consideradas na leitura do Gini.
3. A série de Gini sem benefícios é simulada/contrafactual, conforme a fonte.
4. A participação dos programas sociais na renda total não isola os domicílios pobres.
5. A análise é descritiva e não permite atribuir causalmente mudanças de pobreza ou desigualdade às transferências sociais.

## Uso de inteligência artificial

O autor declara que utilizou o ChatGPT como ferramenta de apoio à organização, revisão e documentação do trabalho. A responsabilidade pelo conteúdo final permanece com o autor.

## Referência do trabalho

SANTOS, Caio Miranda. *Pobreza monetária e transferências sociais no Brasil: uma análise descritiva entre 2012 e 2024*. Universidade Federal de Juiz de Fora, 2026.

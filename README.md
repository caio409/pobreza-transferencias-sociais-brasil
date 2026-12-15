# Pobreza monetária e transferências sociais no Brasil (2012–2024)

**Autor:** Caio Miranda Santos  
**Instituição:** Universidade Federal de Juiz de Fora (UFJF)

Este repositório reúne o artigo, a base de dados, a documentação das fontes, a auditoria documental e os arquivos de reprodução computacional. A análise utiliza estatísticas agregadas do IBGE e tem caráter descritivo.

## Comece por aqui: roteiro de leitura

O material foi organizado para que a leitura possa ser feita nesta ordem:

1. **[Artigo completo](artigo/artigo_completo.md)** — apresenta a pergunta de pesquisa, o referencial teórico, os métodos, os resultados, as limitações e as referências. As figuras aparecem junto à discussão.
2. **[Caderno de figuras](figuras/galeria_figuras.md)** — reúne os cinco gráficos em uma página própria, com legendas e fontes, para facilitar a visualização.
3. **[Base de dados](dados/base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv)** — arquivo CSV com as 59 observações utilizadas.
4. **[Documentação das fontes](dados/documentacao_fontes_indicadores_corrigida.csv)** — identifica as publicações, links, indicadores e ressalvas.
5. **[Relatório de auditoria](documentacao/relatorio_auditoria_documental_etapa3.csv)** — resume as conferências de valores, a cobertura das séries e os limites de comparação.
6. **[Notebook de análise](notebooks/analise_descritiva_pobreza_transferencias.ipynb)** — permite acompanhar as etapas de leitura, verificação, cálculos e gráficos.
7. **[Script Python](codigo/reproduzir_resultados.py)** — reproduz as verificações, as tabelas de variação e os gráficos.

## Pergunta e objetivo

**Pergunta de pesquisa:** como evoluíram os indicadores de pobreza monetária e desigualdade de renda no Brasil entre 2012 e 2024 e como se comportaram, no mesmo período, os indicadores agregados de renda associados aos programas sociais?

**Objetivo:** descrever a evolução dos indicadores disponíveis e discutir o que eles permitem — e não permitem — concluir sobre a participação das transferências sociais.

## Resumo dos dados

A base contém **59 observações, seis indicadores e sete colunas**. As séries anuais cobrem 2012–2024 para pobreza, extrema pobreza e Gini com e sem benefícios sociais. Os outros dois indicadores possuem anos selecionados, conforme a disponibilidade das publicações.

| Indicador | Anos disponíveis na base | Observações |
|---|---|---:|
| Pobreza monetária | 2012–2024, anual | 13 |
| Extrema pobreza monetária | 2012–2024, anual | 13 |
| Gini com benefícios | 2012–2024, anual | 13 |
| Gini sem benefícios (simulação do IBGE) | 2012–2024, anual | 13 |
| Participação dos programas sociais na renda média domiciliar per capita | 2012, 2019, 2023 e 2024 | 4 |
| Rendimento médio domiciliar per capita, em reais médios de 2024 | 2012, 2023 e 2024 | 3 |

As colunas do arquivo principal são \`ano\`, \`indicador\`, \`valor\`, \`unidade\`, \`conceito_ou_recorte\`, \`observacoes_metodologicas\` e \`fonte\`.

## Método e escopo

- Pesquisa quantitativa, documental e descritiva.
- Utiliza estatísticas públicas agregadas do IBGE; não utiliza microdados individuais.
- Não estima regressões, não realiza testes de hipótese, não faz previsões e não identifica efeitos causais.
- Não interpola nem extrapola os anos sem observações.
- As comparações respeitam a cobertura e a definição de cada indicador.

## Cuidados para interpretar os resultados

1. **Gini sem benefícios:** é uma simulação/contrafactual publicada pelo IBGE, não uma medida observada de desigualdade sem transferências e não uma estimativa causal produzida pelo autor.
2. **Visitas da PNAD Contínua:** a série do Gini utiliza primeiras visitas em 2012–2019 e 2023–2024 e quintas visitas em 2020–2022. O artigo sinaliza essa diferença e interrompe as linhas do gráfico na mudança de visita.
3. **Programas sociais na renda:** o percentual se refere à composição do rendimento médio mensal real domiciliar per capita. Não mede a proporção da renda recebida exclusivamente pelas famílias mais pobres.
4. **Cobertura desigual:** participação dos programas sociais e rendimento médio não possuem observações anuais completas na base. Não foram criados valores para os anos ausentes.
5. **Interpretação causal:** mudanças simultâneas em pobreza, desigualdade e transferências não provam que os programas tenham causado as variações observadas.

## Figuras

Os cinco gráficos estão incorporados ao artigo e também disponíveis separadamente em [figuras/](figuras/). A [galeria de figuras](figuras/galeria_figuras.md) mostra os gráficos em sequência, com as legendas e as fontes.

## Como reproduzir a análise

### Opção 1 — Google Colab

Abra o [notebook no Google Colab](https://colab.research.google.com/github/caio409/pobreza-transferencias-sociais-brasil/blob/main/notebooks/analise_descritiva_pobreza_transferencias.ipynb). O notebook está preparado para clonar este repositório e localizar a pasta \`dados/\` automaticamente quando for aberto em um ambiente Colab sem os arquivos locais.

### Opção 2 — Python no computador

Requisitos: Python 3.10 ou superior, \`pandas\` e \`matplotlib\`.

\`\`\`bash
git clone https://github.com/caio409/pobreza-transferencias-sociais-brasil.git
cd pobreza-transferencias-sociais-brasil
pip install pandas matplotlib
python codigo/reproduzir_resultados.py
\`\`\`

O script lê a base da pasta \`dados/\` e grava a tabela de variações e os gráficos em \`resultados_reproduzidos/\`. Para executar o notebook localmente, abra o arquivo \`.ipynb\` na raiz do repositório usando Jupyter Notebook ou JupyterLab.

## Estrutura de pastas

\`\`\`text
.
├── README.md
├── artigo/
│   └── artigo_completo.md
├── codigo/
│   └── reproduzir_resultados.py
├── dados/
│   ├── base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv
│   └── documentacao_fontes_indicadores_corrigida.csv
├── documentacao/
│   └── relatorio_auditoria_documental_etapa3.csv
├── figuras/
│   ├── galeria_figuras.md
│   ├── figura1_pobreza.svg
│   ├── figura2_extrema_pobreza.svg
│   ├── figura3_gini.svg
│   ├── figura4_participacao_programas.svg
│   └── figura5_rendimento_medio.svg
└── notebooks/
    └── analise_descritiva_pobreza_transferencias.ipynb
\`\`\`

## Fontes oficiais

- IBGE — [Síntese de Indicadores Sociais 2025](https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/71016b2eb0a5feb8f7685271b1233db7.pdf): séries de pobreza, extrema pobreza e Gini; Tabela 2.5 para rendimento médio.
- IBGE — [Apresentação da PNAD Contínua: Rendimento de Todas as Fontes 2024](https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/3f1dbea69bb322fa257280c9a282f2dc.pdf): Tabela 7429, utilizada para participação dos programas sociais na composição da renda.
- IBGE — [Informativo Rendimento de Todas as Fontes 2024](https://www.ibge.gov.br/biblioteca/visualizacao/livros/liv102174_informativo.pdf): publicação complementar para os valores de 2019, 2023 e 2024.

Os detalhes de cada indicador, as unidades e as notas de comparabilidade estão nos arquivos CSV da pasta \`dados/\`.

## Uso de inteligência artificial

O autor declara o uso do ChatGPT como apoio à organização, revisão textual, discussão metodológica, conferência descritiva e elaboração do código de tratamento e visualização. Não foram utilizadas as ferramentas Gemini, NotebookLM ou Claude. A seleção dos dados, a conferência das fontes e a responsabilidade pelo conteúdo final são do autor.

## Referência do trabalho

SANTOS, Caio Miranda. *Pobreza monetária e transferências sociais no Brasil: uma análise descritiva entre 2012 e 2024*. Universidade Federal de Juiz de Fora, 2026.

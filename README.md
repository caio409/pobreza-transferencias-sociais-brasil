# Pobreza monetária e transferências sociais no Brasil (2012–2024)

**Autor:** Caio Miranda Santos  
**Instituição:** Universidade Federal de Juiz de Fora (UFJF)

## Sobre o projeto

Este repositório reúne os materiais do artigo acadêmico **“Pobreza monetária e transferências sociais no Brasil: uma análise descritiva entre 2012 e 2024”**. O estudo organiza e descreve indicadores agregados de pobreza monetária, extrema pobreza, desigualdade de renda, participação de programas sociais na renda total e rendimento domiciliar per capita.

**Pergunta de pesquisa:** Como evoluíram os indicadores de pobreza monetária e desigualdade de renda no Brasil entre 2012 e 2024 e o que os indicadores agregados revelam sobre a participação das transferências sociais na distribuição de renda?

## Escopo e método

- Pesquisa quantitativa, documental, descritiva e exploratória.
- Utiliza estatísticas públicas agregadas, principalmente do IBGE; não utiliza microdados nem registros individuais.
- Não estima efeitos causais, não realiza previsões e não utiliza modelos econométricos ou de aprendizado de máquina no artigo final.
- Não interpola nem extrapola anos sem observações.
- As séries possuem cobertura temporal diferente; por isso, cada indicador deve ser interpretado considerando seus anos, conceitos, universos e unidades.
- O Gini “sem benefícios” é um cenário simulado/contrafactual publicado na fonte, não um valor observado nem uma estimativa causal produzida neste trabalho.
- A participação de programas sociais na renda total não deve ser interpretada como a parcela recebida especificamente pelas famílias mais pobres.

## Estrutura do repositório

```text
.
├── README.md
├── artigo/
│   ├── artigo_completo.md
│   ├── artigo_Caio_Miranda_Santos_Etapa3_revisado.docx
│   └── artigo_Caio_Miranda_Santos_Etapa3_revisado.pdf
├── dados/
│   ├── base_indicadores_pobreza_transferencias_2012_2024_corrigida.csv
│   └── documentacao_fontes_indicadores_corrigida.csv
├── documentacao/
│   └── relatorio_auditoria_documental_etapa3.csv
├── codigo/
│   └── reproduzir_resultados.py
├── notebooks/
│   └── analise_descritiva_pobreza_transferencias.ipynb
└── figuras/
    └── gráficos utilizados no artigo
```

## Dados e documentação

A base principal está em `dados/`. Cada linha corresponde a uma observação de um indicador em determinado ano. As colunas descrevem ano, indicador, valor, unidade, recorte/conceito, observações metodológicas e fonte. O arquivo de documentação registra as fontes e os recortes dos indicadores. O relatório de auditoria apresenta verificações documentais e ressalvas.

As fontes institucionais indicadas na documentação incluem:

- IBGE, **Síntese de Indicadores Sociais 2025**: https://www.ibge.gov.br/estatisticas/sociais/populacao/9221-sintese-de-indicadores-sociais.html
- IBGE, **Rendimento de Todas as Fontes 2024**: https://www.ibge.gov.br/estatisticas/sociais/trabalho/17270-pnad-continua.html
- Portal de publicações e tabelas do IBGE: https://www.ibge.gov.br/

Consulte também as colunas `fonte`, `conceito_ou_recorte` e `observacoes_metodologicas` da base e o CSV de documentação antes de comparar séries.

## Como reproduzir

### Opção 1 — Google Colab

1. Abra o notebook em `notebooks/analise_descritiva_pobreza_transferencias.ipynb`.
2. Envie o notebook e os dois CSVs da pasta `dados/` para o Colab (ou clone/baixe este repositório).
3. Execute as células na ordem apresentada. O notebook utiliza `pandas` e `matplotlib` para conferir a estrutura, calcular estatísticas descritivas, variações e gráficos.

### Opção 2 — Python local

Requisitos: Python 3.10 ou superior, `pandas` e `matplotlib`.

```bash
pip install pandas matplotlib
python codigo/reproduzir_resultados.py
```

Execute o comando a partir da raiz do repositório. O script localiza o CSV principal em `dados/` e grava os resultados na pasta `resultados_reproduzidos/` da raiz.

## Limitações importantes

1. A cobertura temporal varia entre indicadores; as comparações são feitas apenas entre observações disponíveis.
2. Diferenças de visita da PNAD e de definições estatísticas devem ser consideradas na leitura do Gini.
3. A série de Gini sem benefícios é simulada/contrafactual, conforme a fonte.
4. A participação de programas sociais na renda total não isola os domicílios pobres.
5. A análise é descritiva e não permite atribuir causalmente mudanças de pobreza ou desigualdade às transferências sociais.
6. A base é uma consolidação documental de estatísticas publicadas. Para uso em pesquisa posterior, recomenda-se conferir os valores e metadados diretamente nas publicações e tabelas originais citadas.

## Uso de inteligência artificial

O autor declara que utilizou o ChatGPT como ferramenta de apoio à organização, revisão e documentação do trabalho. A seleção do problema, as decisões metodológicas, a conferência das fontes e a responsabilidade pelo conteúdo final permanecem sob responsabilidade do autor.

## Licença e citação

Este repositório foi preparado para fins acadêmicos e de avaliação da disciplina. As estatísticas permanecem atribuídas às instituições produtoras indicadas nos arquivos de documentação. Para citar o trabalho, utilize:

> SANTOS, Caio Miranda. *Pobreza monetária e transferências sociais no Brasil: uma análise descritiva entre 2012 e 2024*. Universidade Federal de Juiz de Fora, 2026.

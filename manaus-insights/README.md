# Manaus Insights 🌿

Painel educacional de indicadores públicos de Manaus, com filtros temáticos, visualização e download dos dados. O projeto usa Python, Pandas e Streamlit.

## Execução

```bash
pip install -r requirements.txt
streamlit run app.py
```

Também é possível usar o repositório em uma hospedagem compatível com Streamlit. GitHub Pages hospeda a demonstração estática em `index.html` e não executa Python.

## Dados e limitações

Os indicadores são uma cópia estática da página [IBGE Cidades e Estados — Manaus](https://www.ibge.gov.br/cidades-e-estados/am/manaus.html), consultada em 30/12/2026. Cada registro informa seu ano de referência. A população do Censo e a estimativa têm metodologias diferentes, portanto não devem ser interpretadas como crescimento observado. Os dados não se atualizam automaticamente. O gráfico mostra um indicador de cada vez e não representa uma série histórica. Código IBGE do município: 1302603.

A demonstração estática reproduz os mesmos valores do arquivo CSV, mantidos separadamente no HTML e pode ser aberta pelo GitHub Pages.

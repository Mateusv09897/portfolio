from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Manaus Insights", page_icon="🌿", layout="wide")
df = pd.read_csv(Path(__file__).parent / "indicadores.csv")
st.title("🌿 Manaus Insights")
st.caption("Um retrato da cidade a partir de indicadores públicos do IBGE")
st.info("Os indicadores têm anos e metodologias diferentes. Os dados são uma cópia estática e não são atualizados automaticamente.")
selected = st.multiselect("Escolha os temas", df["categoria"].unique(), default=list(df["categoria"].unique()))
filtered = df[df["categoria"].isin(selected)]
if filtered.empty:
    st.warning("Selecione pelo menos um tema para visualizar os indicadores.")
else:
    cols = st.columns(3)
    for index, (_, row) in enumerate(filtered.iterrows()):
        value = f'{row.valor:,.3f}'.rstrip('0').rstrip('.').replace(',', 'X').replace('.', ',').replace('X', '.')
        with cols[index % 3]:
            st.metric(row.indicador, f'{value} {row.unidade}')
            st.caption(f'{row.ano} · {row.descricao}')
    st.subheader("Explore um indicador")
    choice = st.selectbox("Indicador", filtered["indicador"].tolist())
    item = filtered[filtered["indicador"] == choice].iloc[0]
    st.bar_chart(pd.DataFrame({"Valor": [item.valor]}, index=[str(item.ano)]))
    st.caption(f'{item.unidade} · ano de referência {item.ano}. A barra representa um único valor, sem série histórica.')
    st.subheader("Dados utilizados")
    st.dataframe(filtered, hide_index=True, use_container_width=True)
    st.download_button("Baixar dados em CSV", filtered.to_csv(index=False).encode('utf-8-sig'), "manaus_indicadores.csv", "text/csv")
st.markdown("Fonte: [IBGE — Manaus, Cidades e Estados](https://www.ibge.gov.br/cidades-e-estados/am/manaus.html). Consulte a fonte para definições, revisões e atualizações.")

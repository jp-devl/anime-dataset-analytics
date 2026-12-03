from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================================
# CONFIGURACAO
# ==========================================================

st.set_page_config(
    page_title="Anime Dataset | Data Analytics",
    page_icon="🎌",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "anime-dataset-2026.csv"


# ==========================================================
# IDENTIDADE VISUAL
# ==========================================================

st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
        color: #e2e8f0;
    }

    [data-testid="stSidebar"] {
        background-color: #111c30;
        border-right: 1px solid #24334d;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #17243a, #111c30);
        border: 1px solid #263957;
        padding: 20px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #94a3b8;
    }

    [data-testid="stMetricValue"] {
        color: #60a5fa;
    }

    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #f1f5f9;
        margin-bottom: 0;
    }

    .subtitle {
        color: #94a3b8;
        margin-top: 5px;
        margin-bottom: 25px;
    }

    .section-title {
        color: #e2e8f0;
        font-size: 1.2rem;
        font-weight: 700;
        margin-top: 15px;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: #111c30;
        border: 1px solid #263957;
        border-radius: 12px;
        padding: 10px;
    }

    /* ===== SIDEBAR PREMIUM ===== */

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101a30 0%, #0b1222 100%);
        border-right: 1px solid #26385d;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    [data-testid="stSidebar"] .block-container {
        padding-top: 1.2rem;
    }

    .brand-card {
        padding: 15px 10px 22px;
        margin-bottom: 20px;
        text-align: center;
        border-bottom: 1px solid #293957;
    }

    .brand-logo {
        width: 74px;
        height: 74px;
        margin: 0 auto 10px;
        display: block;
    }

    .brand-name {
        color: #f1f5ff;
        font-size: 23px;
        font-weight: 850;
        letter-spacing: 1px;
        margin: 0;
    }

    .brand-name span {
        color: #60a5fa;
    }

    .brand-subtitle {
        color: #8fa3c5;
        font-size: 10px;
        letter-spacing: 1.5px;
        margin-top: 7px;
        text-transform: uppercase;
    }

    .sidebar-heading {
        color: #a9bce0;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.8px;
        margin: 12px 0 8px;
        text-transform: uppercase;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > label {
        display: none;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] {
        gap: 7px;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > div {
        gap: 7px;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        background: #16233c;
        border: 1px solid #263958;
        border-radius: 10px;
        padding: 9px 12px;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: #203456;
        border-color: #4389ed;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        background: linear-gradient(100deg, #174b91, #253d79);
        border: 1px solid #398cff;
        box-shadow: 0 0 12px rgba(45, 130, 255, 0.18);
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label p {
        color: #e5edff;
        font-weight: 600;
        font-size: 13px;
    }

    .filter-panel {
        background: linear-gradient(145deg, #14213a, #101a2e);
        border: 1px solid #2c4168;
        border-radius: 14px;
        padding: 13px 12px;
        margin-top: 15px;
        margin-bottom: 12px;
    }

    .filter-title {
        color: #f1f5ff;
        font-size: 15px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 12px;
    }

    [data-testid="stSidebar"] [data-testid="stMultiSelect"] > label,
    [data-testid="stSidebar"] [data-testid="stSlider"] > label {
        color: #b9c9e5;
        font-weight: 650;
        font-size: 12px;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #172642;
        border: 1px solid #354d76;
        border-radius: 9px;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: #245ca4;
        border-radius: 6px;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] span {
        color: white;
    }

    [data-testid="stSidebar"] [data-testid="stSlider"] {
        padding-top: 8px;
    }

    [data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"] {
        background-color: #60a5fa;
        border-color: #60a5fa;
    }

    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: #8398bb;
        font-size: 11px;
    }

    [data-testid="stSidebar"] hr {
        border-color: #293957;
        margin: 18px 0;
    }

</style>
""", unsafe_allow_html=True)


# ==========================================================
# CARREGAMENTO DOS DADOS
# ==========================================================

@st.cache_data
def carregar_dados():
    df = pd.read_csv(CSV_PATH)

    df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
    df["Scored By"] = pd.to_numeric(df["Scored By"], errors="coerce")

    return df


if not CSV_PATH.exists():
    st.error("Arquivo anime-dataset-2026.csv não encontrado.")
    st.stop()

try:
    df = carregar_dados()
except Exception as erro:
    st.error(f"Não foi possível carregar o dataset: {erro}")
    st.stop()


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.markdown("""
<div class="brand-card">
    <svg class="brand-logo" viewBox="0 0 100 100"
         xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="logoGradient" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="#38bdf8"/>
                <stop offset="100%" stop-color="#8b5cf6"/>
            </linearGradient>
        </defs>
        <rect x="9" y="55" width="15" height="34" rx="4"
              fill="url(#logoGradient)"/>
        <rect x="33" y="37" width="15" height="52" rx="4"
              fill="url(#logoGradient)"/>
        <rect x="57" y="17" width="15" height="72" rx="4"
              fill="url(#logoGradient)"/>
        <path d="M12 43 L38 26 L59 30 L87 7"
              fill="none" stroke="#fbbf24" stroke-width="5"
              stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M72 7 L87 7 L85 22"
              fill="none" stroke="#fbbf24" stroke-width="5"
              stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    <p class="brand-name">ANIME <span>DATASET</span></p>
    <p class="brand-subtitle">Plataforma de exploração e análise</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(
    '<div class="sidebar-heading">Navegação</div>',
    unsafe_allow_html=True,
)

pagina = st.sidebar.radio(
    "NAVEGAÇÃO",
    [
        "Visão geral",
        "Ranking de animes",
        "Análise de gêneros",
        "Exploração dos dados",
    ],
    label_visibility="collapsed",
)

st.sidebar.markdown(
    '<div class="filter-panel">'
    '<div class="filter-title">✦ FILTROS</div>'
    '</div>',
    unsafe_allow_html=True,
)

tipos = sorted(df["Type"].dropna().unique().tolist())

tipos_selecionados = st.sidebar.multiselect(
    "Tipo de anime",
    options=tipos,
    default=tipos,
    placeholder="Selecione os formatos",
)

generos_disponiveis = sorted({
    genero.strip()
    for lista in df["Genres"].dropna()
    for genero in str(lista).split(",")
    if genero.strip() and genero.strip().upper() != "UNKNOWN"
})

generos_selecionados = st.sidebar.multiselect(
    "Gêneros",
    options=generos_disponiveis,
    placeholder="Todos os gêneros",
)

nota_minima = st.sidebar.slider(
    "Nota mínima",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.5,
    format="%.1f",
)

st.sidebar.caption("Os filtros são aplicados em todas as páginas.")

df_filtrado = df.copy()

df_filtrado = df_filtrado[
    df_filtrado["Type"].isin(tipos_selecionados)
]

df_filtrado = df_filtrado[
    df_filtrado["Score"].fillna(0) >= nota_minima
]

if generos_selecionados:
    padrao_generos = "|".join(
        pd.Series(generos_selecionados).str.replace(
            r"([.*+?^${}()|[\]\\])", r"\\\1", regex=True
        )
    )

    df_filtrado = df_filtrado[
        df_filtrado["Genres"].str.contains(
            padrao_generos,
            case=False,
            na=False,
            regex=True,
        )
    ]

# CABECALHO
# ==========================================================

st.markdown(
    '<p class="main-title">Anime Data Analytics</p>',
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="subtitle">Explore, visualize e descubra padrões no universo dos animes.</p>',
    unsafe_allow_html=True,
)


# ==========================================================
# INDICADORES
# ==========================================================

col1, col2, col3, col4 = st.columns(4)

total_animes = len(df_filtrado)
nota_media = df_filtrado["Score"].mean()
total_tipos = df_filtrado["Type"].nunique()
total_generos = len({
    genero.strip()
    for lista in df_filtrado["Genres"].dropna()
    for genero in str(lista).split(",")
    if genero.strip() and genero.strip().upper() != "UNKNOWN"
})

col1.metric("ANIMES ANALISADOS", f"{total_animes:,}".replace(",", "."))
col2.metric("NOTA MÉDIA", f"{nota_media:.2f}" if pd.notna(nota_media) else "—")
col3.metric("TIPOS IDENTIFICADOS", total_tipos)
col4.metric("GÊNEROS IDENTIFICADOS", total_generos)

st.divider()


# ==========================================================
# PAGINA: VISAO GERAL
# ==========================================================

if pagina == "Visão geral":

    st.markdown("### Visão geral do catálogo")
    st.caption("Indicadores e distribuições dos registros selecionados.")

    esquerda, direita = st.columns(2)

    with esquerda:
        dados_notas = df_filtrado.dropna(subset=["Score"])

        fig_notas = px.histogram(
            dados_notas,
            x="Score",
            nbins=30,
            title="Distribuição das notas",
            color_discrete_sequence=["#3b82f6"],
        )

        fig_notas.update_layout(
            template="plotly_dark",
            paper_bgcolor="#111c30",
            plot_bgcolor="#111c30",
            xaxis_title="Nota",
            yaxis_title="Quantidade de animes",
            margin=dict(l=20, r=20, t=55, b=20),
        )

        st.plotly_chart(fig_notas, use_container_width=True)

    with direita:
        dados_tipos = (
            df_filtrado["Type"]
            .value_counts()
            .rename_axis("Tipo")
            .reset_index(name="Quantidade")
        )

        fig_tipos = px.pie(
            dados_tipos,
            names="Tipo",
            values="Quantidade",
            hole=0.55,
            title="Distribuição por tipo",
            color_discrete_sequence=px.colors.qualitative.Set2,
        )

        fig_tipos.update_layout(
            template="plotly_dark",
            paper_bgcolor="#111c30",
            margin=dict(l=20, r=20, t=55, b=20),
        )

        st.plotly_chart(fig_tipos, use_container_width=True)

    
    st.markdown("### Animes em destaque")
    st.caption("Os 10 títulos com as maiores notas dentro dos filtros selecionados.")

    top_animes = (
        df_filtrado.dropna(subset=["Score"])
        .sort_values("Score", ascending=False)
        .head(10)
        .reset_index(drop=True)
    )

    # Galeria de capas
    for inicio in range(0, len(top_animes), 4):
        linha = top_animes.iloc[inicio:inicio + 4]
        colunas = st.columns(4)

        for coluna, (_, anime) in zip(colunas, linha.iterrows()):
            with coluna:
                with st.container(border=True):

                    imagem = anime.get("Image URL")

                    if pd.notna(imagem) and str(imagem).startswith("http"):
                        try:
                            st.image(
                                imagem,
                                use_container_width=True,
                            )
                        except Exception:
                            st.info("Capa indisponível")
                    else:
                        st.info("Capa não cadastrada")

                    st.markdown(f"**{anime['Name']}**")

                    st.markdown(
                        f"⭐ **{anime['Score']:.2f}**"
                        f"  ·  {anime['Type']}"
                    )

                    membros = anime.get("Members", 0)

                    if pd.notna(membros):
                        st.caption(
                            f"👥 {int(membros):,} membros".replace(",", ".")
                        )



    # ==========================================================
# PAGINA: RANKING
# ==========================================================

elif pagina == "Ranking de animes":

    st.markdown("### Ranking de animes")
    st.caption("Classificação dos títulos pelas notas registradas no dataset.")

    quantidade = st.selectbox(
        "Quantidade de animes",
        [10, 20, 30, 50],
    )

    top = (
        df_filtrado.dropna(subset=["Score"])
        .sort_values("Score", ascending=False)
        .head(quantidade)
        .sort_values("Score", ascending=True)
    )

    fig = px.bar(
        top,
        x="Score",
        y="Name",
        orientation="h",
        text="Score",
        color="Score",
        color_continuous_scale="Blues",
        title=f"Top {quantidade} animes por nota",
    )

    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111c30",
        plot_bgcolor="#111c30",
        xaxis_title="Nota média",
        yaxis_title="",
        coloraxis_showscale=False,
        margin=dict(l=20, r=50, t=55, b=20),
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        top.sort_values("Score", ascending=False)[
            ["Name", "Score", "Scored By", "Members", "Favorites"]
        ],
        use_container_width=True,
        hide_index=True,
    )


# ==========================================================
# PAGINA: GENEROS
# ==========================================================

elif pagina == "Análise de gêneros":

    st.markdown("### Análise de gêneros")
    st.caption("Frequência dos gêneros presentes nos títulos selecionados.")

    generos = (
        df_filtrado["Genres"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
    )

    generos = generos[generos.str.upper() != "UNKNOWN"]

    frequencia = (
        generos.value_counts()
        .head(20)
        .rename_axis("Gênero")
        .reset_index(name="Quantidade")
    )

    fig = px.bar(
        frequencia.sort_values("Quantidade"),
        x="Quantidade",
        y="Gênero",
        orientation="h",
        text="Quantidade",
        title="20 gêneros mais frequentes",
        color="Quantidade",
        color_continuous_scale="Blues",
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111c30",
        plot_bgcolor="#111c30",
        coloraxis_showscale=False,
        margin=dict(l=20, r=30, t=55, b=20),
    )

    st.plotly_chart(fig, use_container_width=True)


# ==========================================================
# PAGINA: EXPLORACAO
# ==========================================================

elif pagina == "Exploração dos dados":

    st.markdown("### Exploração dos dados")
    st.caption("Consulte os registros e conheça a estrutura do dataset.")

    st.markdown("#### Prévia dos registros")

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("#### Informações dos atributos")

    informacoes = pd.DataFrame({
        "Atributo": df_filtrado.columns,
        "Tipo de dado": df_filtrado.dtypes.astype(str).values,
        "Valores preenchidos": df_filtrado.notna().sum().values,
        "Valores ausentes": df_filtrado.isna().sum().values,
    })

    st.dataframe(
        informacoes,
        use_container_width=True,
        hide_index=True,
    )

    csv_exportacao = df_filtrado.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        "Baixar dados filtrados (CSV)",
        data=csv_exportacao,
        file_name="anime_dataset_filtrado.csv",
        mime="text/csv",
    )


# ==========================================================
# RODAPE
# ==========================================================

st.divider()
st.caption("ANIME DATASET | Projeto de Mineração de Dados")


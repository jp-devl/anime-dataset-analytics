import pandas as pd
import plotly.express as px

# 1. Carrega o dataset
df = pd.read_csv("anime-dataset-2026.csv")

# 2. Garante que a coluna Score é numérica e limpa dados vazios
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
df = df.dropna(subset=["Score"])

# 3. Pega o TOP 10 animes com as maiores notas
df_top = df.sort_values(by="Score", ascending=False).head(10).reset_index(drop=True)

# 4. Cria o gráfico de barras horizontal base
fig = px.bar(
    df_top,
    x="Score",
    y="Name",
    orientation="h",
    title="🏆 [ANIME_DATASET] // Painel de Elite: Top 10 Animes com Galeria de Capas",
    labels={"Score": "Nota Média (Score)", "Name": "Nome do Anime"},
    text="Score",
    color="Score",
    color_continuous_scale="Plasma",
)

# Formata o texto da nota para mostrar apenas 2 casas decimais
fig.update_traces(texttemplate="%{text:.2f}", textposition="inside")

# Inverte o eixo Y para o 1º colocado ficar no topo
fig.update_layout(yaxis={"categoryorder": "total ascending"})

# 5. Alinha todas as capas perfeitamente em uma coluna vertical na direita (x fixo em 9.32)
# Isso elimina totalmente a sobreposição, mantendo cada capa na linha do seu respectivo anime
coluna_imagem = (
    "Image URL" if "Image URL" in df_top.columns else df_top.columns[-1]
)

for i, row in df_top.iterrows():
    img_url = row[coluna_imagem]
    if pd.notna(img_url) and str(img_url).startswith("http"):
        fig.add_layout_image(
            dict(
                source=img_url,
                xref="x",
                yref="y",
                x=9.32,  # Posição X fixa: cria uma coluna reta e organizada de capas
                y=row["Name"],  # Alinhado exatamente na linha do anime
                xanchor="left",
                yanchor="middle",
                sizex=0.35,  # Tamanho grande e nítido
                sizey=0.90,  # Altura preenchendo perfeitamente o espaço da linha
                sizing="contain",
                layer="above",
            )
        )

# 6. Configura o layout tecnológico, transições fluidas e remove bordas brancas
fig.update_layout(
    plot_bgcolor="#0d1117",
    paper_bgcolor="#0d1117",  # Fundo 100% escuro sem bordas brancas
    font=dict(color="#c9d1d9", family="Arial", size=14),
    title_font=dict(color="#58a6ff", size=18, family="Arial"),
    xaxis=dict(
        showgrid=True, gridcolor="#30363d", range=[8.5, 9.8]
    ),  # Zoom perfeito abrangendo barras e capas
    yaxis=dict(showgrid=False),
    margin=dict(l=280, r=160, t=90, b=50),
    transition={
        "duration": 600,
        "easing": "cubic-in-out",
    },  # Efeito de animação suave
)

# Configuração para renderizar responsivo e sem barras de rolagem estranhas
config = {"responsive": True, "displayModeBar": True}

# 7. Exibe o painel interativo no navegador
fig.show(config=config)
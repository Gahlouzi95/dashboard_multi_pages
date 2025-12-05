# pages/dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

@st.cache_data
def load_and_prepare_data():
    """Charge et prépare les données des fontaines à eau RATP"""
    df = pd.read_csv('fontaines-a-eau-dans-le-reseau-ratp.csv', sep=';', encoding='utf-8-sig')
    
    df.columns = [
        'id_ratp', 'ligne', 'station', 'longitude', 'latitude', 
        'id_idm', 'adresse', 'code_postal', 'commune', 
        'num_acces', 'nom_acces', 'zone_controlee', 'point_geo'
    ]
    
    df['zone_controlee'] = df['zone_controlee'].fillna('non renseigné')
    df['nom_acces'] = df['nom_acces'].fillna('Non spécifié')
    df['type_ligne'] = df['ligne'].apply(lambda x: 'RER' if x in ['A', 'B', 'C', 'D', 'E'] else 'Métro')
    df['region'] = df['code_postal'].apply(lambda x: 'Paris' if x >= 75000 and x < 76000 else 'Banlieue')
    df = df.sort_values('ligne')
    
    return df


def create_line_distribution_chart(df):
    """Crée un graphique de distribution des fontaines par ligne"""
    line_counts = df['ligne'].value_counts().sort_index()
    
    fig = px.bar(
        x=line_counts.index,
        y=line_counts.values,
        labels={'x': 'Ligne', 'y': 'Nombre de fontaines'},
        title='Distribution des fontaines par ligne de métro/RER',
        color=line_counts.values,
        color_continuous_scale='Greens'
    )
    
    fig.update_layout(
        xaxis_title="Ligne",
        yaxis_title="Nombre de fontaines",
        font=dict(size=12),
        showlegend=False,
        height=400
    )
    
    return fig


def create_map_visualization(df_filtered):
    """Crée une carte interactive des fontaines avec couleurs officielles RATP"""
    
    couleurs_ratp = {
        '1': '#FFCD00',   # Jaune
        '2': '#0064B0',   # Bleu
        '3': '#9F9825',   # Vert olive
        '4': '#C04191',   # Violet/Rose
        '5': '#F28E42',   # Orange
        '6': '#83C491',   # Vert clair
        '7': '#F3A4BA',   # Rose
        '8': '#CEADD2',   # Mauve
        '9': '#D5C900',   # Jaune
        '10': '#E3B32A',  # Jaune orangé
        '11': '#8D5E2A',  # Marron
        '12': '#00814F',  # Vert foncé
        '13': '#82C8E6',  # Bleu clair
        '14': '#8B5EA8',  # Violet
        'A': '#E3051C',   # Rouge
    }
    
    df_sorted = df_filtered.copy()
    
    def sort_key(ligne):
        ligne = str(ligne)
        if ligne.isdigit():
            return (0, int(ligne))
        elif ligne[:-3].isdigit() and ligne.endswith('bis'):
            return (0, int(ligne[:-3]) + 0.5)
        else:
            return (1, ligne)
    
    df_sorted['sort_key'] = df_sorted['ligne'].apply(sort_key)
    df_sorted = df_sorted.sort_values('sort_key')
    
    fig = px.scatter_mapbox(
        df_sorted,
        lat='latitude',
        lon='longitude',
        hover_name='station',
        hover_data={'ligne': True, 'adresse': True, 'zone_controlee': True, 
                    'latitude': False, 'longitude': False, 'sort_key': False},
        color='ligne',
        color_discrete_map=couleurs_ratp,
        category_orders={'ligne': sorted(df_sorted['ligne'].unique(), key=sort_key)},
        zoom=11,
        title='Localisation géographique des fontaines'
    )
    
    fig.update_layout(
        mapbox_style="open-street-map",
        height=500,
        margin={"r":0,"t":40,"l":0,"b":0},
        legend=dict(
            title="Ligne",
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.02
        )
    )
    
    fig.update_traces(marker=dict(size=12))
    
    return fig


def create_zone_comparison_chart(df):
    """Crée un graphique comparant zones contrôlées vs non contrôlées"""
    zone_counts = df['zone_controlee'].value_counts()
    
    fig = px.pie(
        values=zone_counts.values,
        names=zone_counts.index,
        title='Répartition des fontaines par type de zone',
        color_discrete_sequence=['#00D9A3', '#26F0CE', '#00A876']
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    
    return fig


df = load_and_prepare_data()
    
st.title("💧 Dashboard d'analyse des fontaines à eau RATP")
st.markdown("""
Ce dashboard présente l'analyse des **81 fontaines à eau** installées dans le réseau RATP (métro et RER).
Explorez la distribution, la localisation et les caractéristiques de ces équipements.
""")

st.markdown("---")

# KPIs en haut
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total fontaines", len(df))

with col2:
    st.metric("Lignes équipées", df['ligne'].nunique())

with col3:
    st.metric("Communes desservies", df['commune'].nunique())

with col4:
    zone_ctrl = len(df[df['zone_controlee'] == 'en zone contrôlée'])
    st.metric("En zone contrôlée", zone_ctrl)

st.markdown("---")

# Filtres interactifs
st.subheader("🔍 Filtres interactifs")

col_filter1, col_filter2, col_filter3 = st.columns(3)

with col_filter1:
    selected_lines = st.multiselect(
        "Sélectionner les lignes",
        options=sorted(df['ligne'].unique()),
        default=sorted(df['ligne'].unique())
    )

with col_filter2:
    selected_type = st.selectbox(
        "Type de transport",
        options=['Tous', 'Métro', 'RER']
    )

with col_filter3:
    selected_zone = st.selectbox(
        "Zone contrôlée",
        options=['Toutes', 'en zone contrôlée', 'non renseigné']
    )

# Application des filtres
df_filtered = df[df['ligne'].isin(selected_lines)]

if selected_type != 'Tous':
    df_filtered = df_filtered[df_filtered['type_ligne'] == selected_type]

if selected_zone != 'Toutes':
    df_filtered = df_filtered[df_filtered['zone_controlee'] == selected_zone]

st.info(f"**{len(df_filtered)} fontaines** correspondent à vos critères de filtrage")

st.markdown("---")

# Visualisations principales
col_viz1, col_viz2 = st.columns(2)

with col_viz1:
    st.plotly_chart(create_line_distribution_chart(df_filtered), use_container_width=True)

with col_viz2:
    st.plotly_chart(create_zone_comparison_chart(df_filtered), use_container_width=True)

# Carte interactive
st.subheader("🗺️ Carte interactive des fontaines")
st.plotly_chart(create_map_visualization(df_filtered), use_container_width=True)

# Tableau de données
st.subheader("📋 Données filtrées")
st.dataframe(
    df_filtered[['ligne', 'station', 'adresse', 'commune', 'zone_controlee']],
    use_container_width=True,
    height=300
)
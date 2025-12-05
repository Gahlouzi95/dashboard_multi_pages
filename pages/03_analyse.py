import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import numpy as np

# --- Définitions (Fonctions et Données de simulation) ---

# Fonction qui crée un graphique pour la comparaison Métro vs RER
def create_type_comparison_chart(df_data):
    # Assurez-vous que 'type_ligne' existe pour éviter une erreur
    if 'type_ligne' not in df_data.columns:
        return go.Figure().add_annotation(text="Colonne 'type_ligne' manquante.", showarrow=False)
        
    type_counts = df_data['type_ligne'].value_counts().reset_index()
    type_counts.columns = ['Type', 'Count']
    fig = px.bar(
        type_counts, 
        x='Type', 
        y='Count', 
        title='Comparaison Fontaines Métro vs RER',
        color='Type',
        color_discrete_map={'Métro': '#00A876', 'RER': '#FFB6C1'}
    )
    fig.update_layout(showlegend=False)
    return fig

# DataFrame de simulation pour que le code fonctionne si vous n'avez pas chargé de fichier
data = {
    'region': np.random.choice(['Paris', 'Banlieue'], size=100, p=[0.7, 0.3]),
    'ligne': np.random.choice([f'M{i}' for i in range(1, 15)] + ['RER A'], size=100),
    'zone_controlee': np.random.choice(['en zone contrôlée', 'hors zone contrôlée'], size=100, p=[0.2, 0.8])
}
df = pd.DataFrame(data)

# Ajout d'une colonne de type de ligne pour la comparaison
df['type_ligne'] = df['ligne'].apply(lambda x: 'RER' if 'RER' in x else 'Métro')

# Pour simuler les lignes les mieux équipées (crée plus de répétitions)
df.loc[df.index[:9], 'ligne'] = 'M1'
df.loc[df.index[9:18], 'ligne'] = 'M4'
df.loc[df.index[18:27], 'ligne'] = 'M14'
df.loc[df.index[27:36], 'ligne'] = 'M13'


# --- CORPS PRINCIPAL : ANALYSES DÉTAILLÉES ---

st.title("📈 Analyses détaillées")

st.markdown("---")

## 📊 Comparaison Métro vs RER et Répartition Géographique
col_analysis1, col_analysis2 = st.columns(2)

with col_analysis1:
    st.plotly_chart(create_type_comparison_chart(df), use_container_width=True)
    st.info("ℹ️ **Note** : Dans ce jeu de données, seule la ligne **RER A** est représentée. Les autres lignes RER (B, C, D, E) ne figurent pas dans les données disponibles.")

with col_analysis2:
    st.subheader("Répartition Paris vs Banlieue")
    region_counts = df['region'].value_counts()
    
    fig = px.pie(
        values=region_counts.values,
        names=region_counts.index,
        title='Distribution géographique',
        color_discrete_sequence=['#00D9A3', '#FFB6C1']
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

## 🏆 Top 10 des lignes les mieux équipées
st.subheader("🏆 Top 10 des lignes les mieux équipées")

top_lines = df['ligne'].value_counts().head(10)

fig = go.Figure(data=[
    go.Bar(
        x=top_lines.values,
        y=top_lines.index.astype(str),
        orientation='h',
        text=top_lines.values,
        textposition='outside',
        marker_color='#00A876'
    )
])

fig.update_layout(
    xaxis_title="Nombre de fontaines",
    yaxis_title="Ligne",
    height=400,
    yaxis={'categoryorder': 'total ascending'}, 
    xaxis=dict(range=[0, top_lines.values.max() * 1.15])
)

st.plotly_chart(fig, use_container_width=True)


st.markdown("---")

## 📝 Principaux enseignements
st.subheader("📝 Principaux enseignements")

top_4_lines = df['ligne'].value_counts().head(4)
if not top_4_lines.empty:
    top_count = top_4_lines.iloc[0]
    top_lines_names = ', '.join(top_4_lines.index.astype(str))
else:
    top_count = 0
    top_lines_names = "Aucune ligne"


controlled_count = len(df[df['zone_controlee'] == 'en zone contrôlée'])
total_count = len(df)
controlled_percentage = (controlled_count / total_count * 100) if total_count > 0 else 0


st.markdown(f"""
### Observations clés :

1. **Couverture du réseau** : **{total_count}** fontaines réparties sur **{df['ligne'].nunique()}** lignes différentes

2. **Distribution inégale** : Les lignes **{top_lines_names}** sont les mieux équipées avec respectivement **{top_count}** fontaines chacune.

3. **Accessibilité** : Seulement **{controlled_count}** fontaines (**{controlled_percentage:.1f}%**) 
    sont situées en zone contrôlée (après validation du titre de transport).

4. **Couverture géographique** : **{len(df[df['region'] == 'Paris'])}** fontaines à Paris et **{len(df[df['region'] == 'Banlieue'])}** en banlieue.

5. **Recommandations** : 
    - Augmenter le nombre de fontaines sur les lignes les moins équipées.
    - Équilibrer la répartition entre Paris et banlieue.
    - Améliorer l'accessibilité en installant plus de fontaines **hors zones contrôlées**.
""")


# ============================
# FOOTER
# ============================
st.markdown("---")
st.markdown(
    f"""
    <div style='text-align: center; color: gray;'>
        💧 Dashboard créé par Ismaël Gahlouzi | Données : Open Data RATP | 
        Dernière mise à jour : {datetime.now().strftime('%d/%m/%Y')}
    </div>
    """, 
    unsafe_allow_html=True
)
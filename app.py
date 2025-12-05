import streamlit as st
from datetime import datetime

# ============================
# CONFIGURATION DE LA PAGE
# ============================
st.set_page_config(
    page_title="Dashboard RATP - Fontaines & CV",
    page_icon="💧",
    layout="wide"
)

# ============================
# PAGE D'ACCUEIL - INTRODUCTION
# ============================

# En-tête avec titre et icône
col1, col2 = st.columns([1, 3])

with col1:
    st.image("https://img.icons8.com/color/256/000000/water.png", width=120)

with col2:
    st.title("💧 Dashboard RATP Fontaines")
    st.markdown("### *Analyse interactive des fontaines à eau du réseau RATP*")

st.markdown("---")

# Introduction
st.markdown("""
## 🎯 Bienvenue !

Ce dashboard présente une **analyse complète et interactive** des **81 fontaines à eau** 
installées dans le réseau RATP (métro et RER parisien).

Créé par **Ismaël Gahlouzi**, Data Analyst en alternance chez KPMG, 
ce projet combine **données réelles**, **visualisations interactives** et **analyses détaillées**.
""")

st.markdown("---")

# Section 3 colonnes - Présentation des onglets
st.markdown("## 📊 Trois onglets pour explorer :")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    ### 👤 **Mon CV**
    
    - 📋 Profil professionnel
    - 💼 Expériences KPMG
    - 🎓 Formation (BUT Science des Données)
    - 🛠️ Compétences techniques
    - 🎯 Objectifs et projets
    
    **Découvre mon parcours data !**
    """)
    st.info("📍 Cliquez sur l'onglet 'CV' pour plus d'infos")

with col2:
    st.markdown("""
    ### 📊 **Dashboard Principal**
    
    - 🗺️ Carte interactive des fontaines
    - 📈 Graphiques de distribution
    - 🔍 Filtres personnalisés
    - 📋 Données détaillées
    - 🎯 4 KPIs clés
    
    **Explore les données en temps réel !**
    """)
    st.info("📍 Cliquez sur l'onglet 'Dashboard' pour explorer")

with col3:
    st.markdown("""
    ### 📈 **Analyses Détaillées**
    
    - 🏆 Top 10 des lignes équipées
    - 📍 Répartition Paris vs Banlieue
    - 🚇 Comparaison Métro vs RER
    - 📝 Observations clés
    - 💡 Recommandations
    
    **Plonge dans les insights !**
    """)
    st.info("📍 Cliquez sur l'onglet 'Analyses' pour découvrir")

st.markdown("---")

# Section - Statistiques clés
st.markdown("## 🔢 Chiffres clés")

stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

with stat_col1:
    st.metric("Fontaines analysées", "81", "🌊")

with stat_col2:
    st.metric("Lignes équipées", "15", "🚇")

with stat_col3:
    st.metric("Communes desservies", "42", "📍")

with stat_col4:
    st.metric("En zone contrôlée", "21", "🔐")

st.markdown("---")

# Section - Technos utilisées
st.markdown("## 🛠️ Stack technique")

tech_col1, tech_col2 = st.columns(2)

with tech_col1:
    st.markdown("""
    ### **Frontend & Visualisation**
    - 🎨 **Streamlit** - Interface interactive
    - 📊 **Plotly** - Graphiques dynamiques
    - 🗺️ **Mapbox** - Cartes interactives
    """)

with tech_col2:
    st.markdown("""
    ### **Backend & Données**
    - 🐍 **Python** - Langage principal
    - 🐼 **Pandas** - Manipulation de données
    - 📁 **CSV** - Open Data RATP
    """)

st.markdown("---")

# Section - À propos du projet
st.markdown("## 📚 À propos du projet")

st.markdown("""
### Contexte

Ce projet a été réalisé dans le cadre de ma **formation BUT Science des Données** à l'IUT Paris Rives de Seine.
Il démontre mes compétences en :

- 📊 **Analyse de données** - Nettoyage, préparation et analyse
- 🎨 **Data visualization** - Création de graphiques et cartes interactives
- 💻 **Développement** - Code modulaire et bien structuré
- 🚀 **Déploiement** - Application Streamlit fonctionnelle

### Source des données

Les données proviennent de l'**Open Data RATP** 
([fontaines-a-eau-dans-le-reseau-ratp.csv](https://opendata.ratp.fr/)).

Ces données permettent d'analyser :
- La distribution des fontaines par ligne
- L'accessibilité (zones contrôlées vs libres)
- La couverture géographique (Paris vs Banlieue)
- Les disparités d'équipement

### Utilité

Avec le changement climatique et les enjeux de bien-être en espace urbain, 
avoir accès à l'eau gratuitement est essentiel. 
Ce dashboard aide à comprendre la **couverture actuelle** et identifier les **zones mal équipées**.
""")

st.markdown("---")

# Section - Prochaines étapes
st.markdown("## 🚀 Prochaines étapes")

steps = """
1. **Explorer le Dashboard** - Utilisez les filtres pour explorer les données
2. **Consulter les Analyses** - Découvrez les insights et recommandations
3. **Lire le CV** - En savoir plus sur mon profil
4. **Feedback** - Des suggestions ? Contactez-moi !
"""

st.markdown(steps)

st.markdown("---")

# Section - Contact et réseaux
st.markdown("## 📞 Me contacter")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    📧 **Email**
    
    isgahlouzi@gmail.com
    """)

with col2:
    st.markdown("""
    📱 **Téléphone**
    
    06 21 08 79 91
    """)

with col3:
    st.markdown("""
    📍 **Localisation**
    
    95240 Cormeilles-En-Parisis
    """)

st.markdown("---")

# Footer
st.markdown(
    f"""
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>💧 <strong>Dashboard RATP - Fontaines à eau</strong></p>
        <p>Créé par Ismaël Gahlouzi | Données : Open Data RATP</p>
        <p>Dernière mise à jour : {datetime.now().strftime('%d/%m/%Y à %H:%M')}</p>
        <p style='font-size: 12px;'>© 2025 - Tous droits réservés</p>
    </div>
    """, 
    unsafe_allow_html=True
)
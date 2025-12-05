# pages/cv.py
import streamlit as st

col_left, col_right = st.columns([1, 3])

with col_left:
    st.markdown("### Ismaël Gahlouzi")
    st.markdown("**Data Analyst**")
    st.markdown("---")

    st.markdown("**📞 Contact :**")
    st.write("📍 95240 Cormeilles-En-Parisis")
    st.write("📱 06 21 08 79 91")
    st.write("📧 isgahlouzi@gmail.com")
    st.markdown("---")
    
    st.markdown("**🌍 Langues :**")
    st.write("Anglais : B2")
    st.write("Espagnol : B1")
    st.markdown("---")
    
    st.markdown("**💪 Soft Skills :**")
    st.write("✓ Rigoureux")
    st.write("✓ Sens de l'organisation")
    st.write("✓ Autonome")
    st.write("✓ Curiosité")
    st.write("✓ Travail en équipe")
    st.markdown("---")
    
    st.markdown("**🎯 Centres d'intérêt :**")
    st.write("⚽ Sports collectifs")
    st.write("🎬 Cinéma")
    st.write("🎮 Jeux vidéo")
    st.markdown("---")
    
    st.markdown("**🚗 Permis**")
    st.write("Permis B")

with col_right:
    st.header("🎯 Objectif professionnel")
    st.write(
        "Attiré par le monde de la donnée et fasciné par son évolution, je souhaite, "
        "à l'aide de ma rigueur, mon sens de l'analyse et mes compétences, acquérir de "
        "nombreux savoir-faire au sein d'un organisme passionné par la data, l'intelligence "
        "artificielle ou le cloud."
    )
    
    st.header("💼 Expériences professionnelles")
    
    st.subheader("Alternance chez KPMG en tant que Data Analyst (2023 - Présent)")
    st.write("""
    - Analyse et traitement des données clients pour améliorer la prise de décision
    - Création de tableaux de bord interactifs avec Power BI pour le suivi des indicateurs clés
    - Automatisation de rapports mensuels via Python pour réduire le temps de production
    - Collaboration avec les équipes métiers pour comprendre leurs besoins et optimiser les outils de data visualisation
    """)
    
    st.subheader("Jobs étudiants - manutention (2023)")
    st.write("Expérience professionnelle orientée tâches opérationnelles et travail en équipe.")
    
    st.header("🎓 Formations")
    
    st.subheader("BUT Science des Données (3ème année) — IUT Paris Rives de Seine (2023-2026)")
    st.write("- Organisation, exploitation et synthèse de données")
    st.write("- Analyse statistique, data mining, indicateurs de performance")
    st.write("- Communication orale et écrite des résultats")
    
    st.subheader("Licence Sciences formelles — Sorbonne Université (2022-2023)")
    st.write("- Mathématiques fondamentales et appliquées")
    st.write("- Informatique théorique et programmation")
    st.write("- Statistiques et probabilités avancées")
    
    st.subheader("Baccalauréat Général — Lycée Julie Victoire Daubié (2019-2022)")
    st.write("- Spécialités : Physique Chimie, SVT, maths complémentaires")
    st.write("- Mention Bien")
    
    st.header("🚀 Projets")
    
    st.write("**📊 Dashboard RATP** : Application Streamlit d'analyse des fontaines à eau dans le réseau RATP (Plotly, Pandas)")
    st.write("**📋 Réalisation d'une enquête** : Création d'un sondage sur le thème de l'IA, analyse et présentation (Excel, PowerPoint)")
    st.write("**🦠 Étude de cas Covid-19** : Synthèse et création de graphiques pour explorer les répercussions psychologiques (Excel, Word)")
    st.write("**💰 Reporting magasin DVD** : Requêtes SQL pour recueillir des informations et améliorer le chiffre d'affaires")
    st.write("**📁 Lecture / écriture de fichiers** : Nettoyage et conversion d'un jeu de données texte en CSV à l'aide de Python")
    
    st.header("🛠️ Compétences")
    
    col_comp1, col_comp2 = st.columns(2)
    
    with col_comp1:
        st.subheader("✅ Maîtrisées")
        st.markdown("""
        - 🐍 **Python** (Pandas, Plotly, Streamlit)
        - 📊 **R** (statistiques, visualisation)
        - 🐬 **SQL** (requêtes, jointures)
        - 📊 **Excel** (tableaux croisés, graphiques)
        - 📄 **Word** (rapports professionnels)
        - 📈 **PowerPoint** (présentations)
        """)
    
    with col_comp2:
        st.subheader("🔄 En apprentissage")
        st.markdown("""
        - 📊 **Power BI** (dashboards)
        - 🗃️ **Access** (bases de données)
        - 📈 **SAS** (analyse statistique)
        - ⚙️ **VBA** (automatisation Excel)
        """)
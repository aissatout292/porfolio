import streamlit as st

# configuration de la page

st.set_page_config("Aissatou, layout=wide")

# titre

st.title ("Profil")

st.markdown("---")

# Informations personnelles
with st.sidebar:
    
    st.title("Aissatou Traore")
    st.header("Technicienne Supérieur en Géomatique")
    st.write("Email:  aissatout292@gmail.com")
    st.write("Adresse: Dakar, Sénégal")
    st.markdown("---")

# Profils

st.write("Je suis Technicienne supérieur en géomatique spécialisée dans beaucoup de domaines à savoir la topographie,la cartographie et la gestion de bases de données spatiales. Experte en analyse et production cartographique. ")

# Formations et Diplomes
st.header("Formations Académiques")
st.write("- Brevet de Technicien Supérieur en Géomatique au Centre d'Entreprenariat et de Développement Technique le G15 ")
st.write("- Baccalauréat à l'Université Cheikh Anta Diop de Dakar ")

# Compétences

st.header("Compétences")
st.markdown("""
- Cartographie
- Topographie
- Analyse spatiale
- Python (base), streamlit
- Dessin de plan
- Collecte de données
""")


# OUtils à utiliser

st.header("Outils")
st.markdown("""
- Suites bureautiques
- Autocad
- Arcgis
- Qgis
- Power AMC
""")


# Projets
st.header("Réalisations")
st.write("""
- Création d'applications cartographiques avec Streamlit  
- Réalisation de cartes thématiques  
- Collecte et traitement de données géospatiales  
- Réalisation de cartes de situations
""")







         
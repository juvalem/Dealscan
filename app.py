import streamlit as st

# Configuration de la page
st.set_page_config(page_title="DealScan 🚀", page_icon="🚀", layout="centered")

# Style Ludique
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #FF4B4B; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎯 DealScan : Chasseur de PME")
st.subheader("Analyse de cible en un clic")

# Formulaire de saisie
with st.container():
    siret = st.text_input("🔢 Entre le numéro SIRET ou le nom :")
    uploaded_file = st.file_uploader("📄 Importe le bilan (PDF)", type="pdf")

if st.button("Lancer l'analyse ⚡"):
    # Simulation de l'analyse (Ici on connectera l'API Pappers/Societe.com)
    st.info(f"Analyse en cours pour : {siret}...")
    
    # --- LOGIQUE DE TEST (Exemple) ---
    # Ici, nous simulerons des chiffres pour l'exemple
    ebe_trouve = 850000  # Ce chiffre viendra de l'extraction automatique
    est_autonome = True
    
    st.divider()
    
    # LE VERDICT LUDIQUE
    if 700000 <= ebe_trouve <= 1200000 and est_autonome:
        st.balloons()
        st.success("## OK GO ! 🚀")
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJueXByeHh6bmZ3bmZ3bmZ3JmVwPXYxX2ludGVybmFsX2dpZl9ieV9pZCZjdD1n/TRFcN7S2uT38mKzK_j/giphy.gif") # Image fusée
        st.write(f"**Points forts :** EBE de {ebe_trouve}€ (Cible parfaite) et management stable.")
    else:
        st.error("## Pas pour toi 🙅‍♂️")
        st.write("L'entreprise ne rentre pas dans tes critères de rentabilité ou d'organisation.")


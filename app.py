# File Organizer Web App (100% Online)
# Framework: Streamlit
# Funziona interamente da browser (anche in ambienti sandbox come ChatGPT)

import streamlit as st
import zipfile
import json
from io import BytesIO

st.set_page_config(page_title="File Organizer AI – Web", layout="centered")

st.title("📂 File Organizer AI – Web Version")
st.write("Carica i tuoi file, l'app li organizza e impara dalle tue scelte.")

# ===== MEMORY (solo sessione, nessuna scrittura su disco) =====
if "rules" not in st.session_state:
    st.session_state.rules = {
        "fattura": "Documenti/Fatture",
        "contratto": "Documenti/Contratti",
        "render": "Design/Render",
        "cad": "Design/CAD",
        "jpg": "Immagini",
        "png": "Immagini",
    }

rules = st.session_state.rules

# ===== UPLOAD =====
files = st.file_uploader("Carica i file", accept_multiple_files=True)

organized = {}

if files:
    st.subheader("📑 Organizzazione file")

    for idx, f in enumerate(files):
        name = f.name.lower()
        folder = None

        # Regole automatiche
        for k, v in rules.items():
            if k in name:
                folder = v
                break

        # Input manuale se non riconosciuto
        if not folder:
            folder = st.text_input(
                f"Cartella per {f.name}",
                key=f"folder_{idx}"
            )
            keyword = st.text_input(
                "Parola chiave da ricordare (opzionale)",
                key=f"keyword_{idx}"
            )
            if folder and keyword:
                rules[keyword.lower()] = folder

        if folder:
            organized.setdefault(folder, []).append(f)

    # ===== ZIP =====
    if organized:
        zip_buffer = BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
            for folder, files_in in organized.items():
                for file in files_in:
                    zipf.writestr(f"{folder}/{file.name}", file.getvalue())

        st.download_button(
            "⬇️ Scarica ZIP organizzato",
            data=zip_buffer.getvalue(),
            file_name="file_organizzati.zip",
            mime="application/zip"
        )

st.markdown("---")
st.caption("Uso personale – nessun file viene salvato sul server")

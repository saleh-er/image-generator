import streamlit as st
from app.generator import ImageGenerator

st.set_page_config(page_title="Générateur d'Images IA", layout="centered")
st.title("🎨 Générateur d'Images avec Stable Diffusion")

st.markdown(
    "Entrez une description (prompt) et générez une image. "
    "Ce projet utilise `diffusers` + `torch`. "
    "⚠️ Attention : le chargement du modèle nécessite un GPU et des tokens Hugging Face."
)

prompt = st.text_input("Prompt", value="un chat cosmique dans l'espace, style peinture numérique")
guidance = st.slider("Guidance scale (créativité vs fidélité)", 1.0, 20.0, 7.5)
steps = st.slider("Nombre de steps (qualité / rapidité)", 1, 100, 50)
seed = st.number_input("Seed (0 = aléatoire)", min_value=0, value=0, step=1)

col1, col2 = st.columns([1, 3])
with col1:
    if st.button("Générer"):
        generator = ImageGenerator()
        with st.spinner("Génération en cours — cela peut prendre du temps..."):
            try:
                img = generator.generate(
                    prompt=prompt,
                    num_inference_steps=steps,
                    guidance_scale=guidance,
                    seed=(None if seed==0 else int(seed))
                )
                st.image(img, use_column_width=True, caption="Image générée")
                st.success("Génération terminée.")
            except Exception as e:
                st.error(f"Erreur pendant la génération: {e}")
with col2:
    st.markdown("### Paramètres")
    st.write("- **Model**: runwayml/stable-diffusion-v1-5 (modifiable dans `generator.py`)")
    st.write("- **Device**: auto-detecte CUDA si disponible")
    st.write("- **Remarque**: installez `transformers`, `diffusers`, `accelerate` et `torch` avant usage.")

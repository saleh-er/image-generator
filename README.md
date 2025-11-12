# Générateur d'Images IA (Stable Diffusion) - Scaffold

Ce dépôt contient un scaffold minimal pour générer des images à partir de texte
en utilisant **Stable Diffusion** via `diffusers` et une interface simple **Streamlit**.

## Contenu
- `app/main.py` : interface Streamlit
- `app/generator.py` : wrapper pour la pipeline Stable Diffusion
- `requirements.txt` : dépendances Python
- `Dockerfile` : image Docker minimale

## Installation (local)
1. Créer un environnement Python 3.10+ (recommandé : venv)
2. Installer dépendances :
   ```bash
   pip install -r requirements.txt
   ```
3. Lancer l'interface :
   ```bash
   streamlit run app/main.py
   ```

## Notes importantes
- Le chargement du modèle Stable Diffusion requiert un GPU et suffisamment de VRAM (idéalement >= 8-16GB).
- Pour utiliser des modèles privés ou accéder à certains modèles Hugging Face, configurez `huggingface-cli login`.
- Pour tests sans GPU, vous pouvez remplacer `torch_dtype=torch.float16` par `torch.float32` dans `app/generator.py`.

## Déploiement Docker
```bash
docker build -t image-generator .
docker run -p 8501:8501 image-generator
```

## Améliorations possibles
- Ajout d'un historique des images générées
- Support multi-modèles (SDXL, DreamShaper...)
- Interface Gradio, authentification, sauvegarde sur S3/DB

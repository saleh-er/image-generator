FROM python:3.10-slim

WORKDIR /app

# Copier les fichiers
COPY . /app

# Installer système minimal
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Installer dépendances Python
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Exposer le port Streamlit
EXPOSE 8501

CMD ["streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]

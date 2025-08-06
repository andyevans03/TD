# Utilisation de l'image Python officielle comme base
FROM python:alpine

# Définir le répertoire de travail
WORKDIR /app

# Installer les dépendances nécessaires (pymongo)
RUN pip install pymongo

# Copier le script seeder.py dans le conteneur
COPY Seeder.py /app/Seeder.py

# Exécuter le script seeder.py
CMD ["python", "Seeder.py"]
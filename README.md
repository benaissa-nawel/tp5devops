---
title: SecureIDS - Intrusion Detection
sdk: docker
app_port: 7860
---

# SecureIDS – Détection pédagogique d'intrusions réseau

API FastAPI utilisant un modèle Random Forest pré-entraîné pour classer des caractéristiques synthétiques de flux réseau en `BENIGN` ou `INTRUSION`.

## Routes
- `GET /` : présentation
- `GET /health` : état du service et chargement du modèle
- `POST /predict` : classification d'un flux réseau
- `GET /metrics` : métriques au format Prometheus

## Exemple de requête `POST /predict`

```json
{
  "duration": 0.1,
  "src_bytes": 50,
  "dst_bytes": 10,
  "count": 70,
  "srv_count": 60,
  "failed_logins": 0
}
```

## Exécution locale avec Docker

```bash
docker build -t secureids .
docker run --rm -p 7860:7860 secureids
```

L'API est alors accessible à l'adresse `http://localhost:7860`.

## Tests avec Postman

Importer le fichier `postman/SecureIDS.postman_collection.json` dans Postman. La variable `base_url` est initialisée à `http://localhost:7860`. Après le déploiement, modifier cette variable avec l'URL directe du Space, par exemple `https://utilisateur-secureids.hf.space`.

La collection contient des requêtes pour `/health`, `/predict` et `/metrics`.

## Déploiement sur Hugging Face Spaces

Créer au préalable un Space avec le SDK Docker, puis définir `HF_TOKEN` dans une variable d'environnement. Le token doit disposer des droits d'écriture sur le Space.

```bash
python CD.py --repo-id UTILISATEUR/NOM-DU-SPACE
```

Le script transfère le projet sans les caches Python ni les environnements virtuels.

## Important

Le modèle est pédagogique et entraîné sur des données synthétiques générées pour ce TP. Il ne constitue pas un IDS validé et ne doit pas être utilisé pour protéger un réseau réel.

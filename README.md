# Helios

Application web apaisée pour l'étude biblique, réalisée avec Flask.

## Aperçu

- **Accueil** : parcours lumineux, verset du jour dynamique et focus programmes Helios.
- **Méditation** : espace d'écriture directe avec invitations à la réflexion.
- **Ressources** : sélection de livres, vidéos et podcasts utiles.
- **Communauté** : annonces d'événements, cercles hebdomadaires et appel au partage.

Palette douce mêlant bleu ciel, horizon et beige ivoire, pour une ambiance calme et lumineuse.

## Prérequis

- Python 3.10+
- Environnement virtuel recommandé (`python -m venv .venv`)

## Installation rapide

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```

Ensuite, ouvrez votre navigateur sur <http://127.0.0.1:5000>.

## Tests

Un test minimal vérifie que la page d'accueil se charge.

```bash
pytest
```

## Structure

```
app.py
requirements.txt
static/
  css/styles.css
templates/
  base.html
  landing.html
  meditation.html
  resources.html
  community.html
```

## Pistes d'évolution

- Persistance des méditations (base de données ou intégration Notion).
- Authentification pour un espace personnel.
- Traduction multilingue et sélection de thèmes.
- Notifications email pour les événements communautaires.

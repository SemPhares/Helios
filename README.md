# Helios — Front de méditation guidée

Une interface Flask minimaliste qui matérialise le concept Helios : un compagnon numérique pour la méditation biblique, alliant suggestions personnalisées, communauté et espace de prise de notes façon Notion.

## Fonctionnalités

- **Landing conversational** : une invite dynamique qui change à chaque chargement et un aperçu du chatbot.
- **Suggestions vivantes** : trois cartes de méditations harmonisées, régénérées à chaque interaction avec le bouton « Surprends-moi ».
- **Barre latérale intelligente** : historique, favoris et recherche unifiés.
- **Navigation par onglets** : ouvrez de nouveaux espaces de travail (méditations, recherches, communauté, etc.).
- **Filtres bibliques interactifs** : sélectionnez versions, livres, chapitres, versets et affichez automatiquement le verset choisi.
- **Espace de rédaction Notion-like** : éditeur riche avec commandes (gras, italique, listes, citations…) et placeholder contextuel.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer le serveur

```bash
flask --app app run --debug
```

Le site est alors accessible sur http://127.0.0.1:5000.

## Tests

```bash
pytest
```

## Structure

```
app.py                  # Application Flask et données mock
templates/              # Templates Jinja (base, landing, méditation)
static/css/style.css    # Styles globaux et components
static/js/main.js       # Logique front : tabs, filtres, éditeur, random
```

## Prochaines pistes

- Intégration d'une API biblique réelle pour remplir le verset sélectionné.
- Persistance des onglets et des notes via base de données ou stockage local.
- Authentification et profils reliés à la communauté Helios.

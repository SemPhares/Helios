from flask import Flask, render_template
import random


PROMPTS = [
    "Que voulez-vous méditer aujourd'hui ?",
    "Sur quel passage souhaitez-vous vous arrêter ?",
    "Quelle inspiration biblique cherchez-vous maintenant ?",
    "Qu'aimeriez-vous explorer dans la Parole aujourd'hui ?",
    "Quel sujet spirituel souhaitez-vous approfondir ?",
]

NAV_LINKS = [
    {"label": "Helios", "href": "#"},
    {"label": "Ressources", "href": "#"},
    {"label": "Communauté", "href": "#"},
    {"label": "Notifications", "href": "#"},
    {"label": "Profil", "href": "#"},
]

WORKSPACE_TABS = [
    {"label": "Méditations", "active": True},
    {"label": "Recherches", "active": False},
    {"label": "Communauté", "active": False},
]

FILTERS = {
    "versions": ["Louis Segond", "Parole de Vie", "NIV", "KJV"],
    "livres": ["Psaumes", "Proverbes", "Jean", "Romains"],
    "chapitres": ["1", "8", "23", "91"],
    "versets": ["1", "5", "11", "27"],
}

SIDEBAR_HISTORY = [
    {"title": "Psaume 23", "subtitle": "Le Seigneur est mon berger"},
    {"title": "Jean 15", "subtitle": "Demeurez en moi"},
    {"title": "Proverbes 3", "subtitle": "Confie-toi en l'Éternel"},
]

SIDEBAR_FAVORITES = [
    {"title": "Esaïe 43", "subtitle": "Ne crains pas"},
    {"title": "Philippiens 4", "subtitle": "La paix de Dieu"},
]

MEDITATION_CARDS = [
    {
        "title": "Chemin de paix",
        "description": "Une méditation guidée autour de Jean 14 pour accueillir la paix dans l'incertitude.",
        "tag": "Réflexion guidée",
    },
    {
        "title": "Force et douceur",
        "description": "Explorez Philippiens 4 pour concilier persévérance et repos intérieur.",
        "tag": "Étude thématique",
    },
    {
        "title": "Louange matinale",
        "description": "Commencez la journée avec Psaume 103 et un temps de gratitude structurée.",
        "tag": "Rituel quotidien",
    },
    {
        "title": "Confiance renouvelée",
        "description": "Plongez dans Proverbes 3 pour revisiter vos engagements et projets.",
        "tag": "Coaching spirituel",
    },
    {
        "title": "Espérance active",
        "description": "Un parcours méditatif sur Romains 8 pour cultiver l'espérance durablement.",
        "tag": "Lecture approfondie",
    },
]

CHAT_SCENES = [
    {
        "author": "Helios",
        "avatar": "bot",
        "content": "Bienvenue ! Dites-m'en plus sur votre intention du jour et je rassemblerai des ressources personnalisées.",
    },
    {
        "author": "Vous",
        "avatar": "user",
        "content": "Je souhaite mieux comprendre comment lâcher prise et faire confiance.",
    },
    {
        "author": "Helios",
        "avatar": "bot",
        "content": "Commençons par une méditation sur Proverbes 3:5-6 et des commentaires qui éclairent la confiance active.",
    },
]


def create_app() -> Flask:
    app = Flask(__name__)

    def build_shared_context(view: str):
        prompt = random.choice(PROMPTS)
        cards = random.sample(MEDITATION_CARDS, k=3)
        return {
            "prompt": prompt,
            "nav_links": NAV_LINKS,
            "workspace_tabs": WORKSPACE_TABS,
            "filters": FILTERS,
            "history": SIDEBAR_HISTORY,
            "favorites": SIDEBAR_FAVORITES,
            "cards": cards,
            "card_pool": MEDITATION_CARDS,
            "chat_scenes": CHAT_SCENES,
            "view": view,
            "prompts": PROMPTS,
        }

    @app.route("/")
    def index():
        context = build_shared_context(view="landing")
        return render_template("index.html", **context)

    @app.route("/meditation")
    def meditation():
        context = build_shared_context(view="meditation")
        return render_template("meditation.html", **context)

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


def get_resources():
    return {
        "books": [
            {
                "title": "Bible en un an",
                "author": "Société Biblique Française",
                "description": "Un parcours quotidien pour relire toute l'Écriture avec un rythme doux."
            },
            {
                "title": "Prier les Psaumes",
                "author": "Timothy Keller",
                "description": "Un guide pratique pour entrer dans la prière poétique et confiante du psautier."
            },
            {
                "title": "Invitation à la lectio divina",
                "author": "Enzo Bianchi",
                "description": "Comprendre et vivre la lectio divina au fil des saisons de la foi."
            }
        ],
        "videos": [
            {
                "title": "BibleProject · L'Évangile selon Jean",
                "url": "https://bibleproject.com/explore/video/gospel-of-john/",
                "description": "Une vision panoramique et artistique du quatrième évangile."
            },
            {
                "title": "Silence et souffle",
                "url": "https://www.youtube.com/watch?v=bjo-MGJQWZU",
                "description": "Un tutoriel fluide pour vivre un temps de silence guidé."
            }
        ],
        "podcasts": [
            {
                "title": "Parole du Jour",
                "url": "https://paroledujour.com/",
                "description": "Une méditation audio courte pour démarrer la journée tournée vers le Christ."
            },
            {
                "title": "Réveil Matinal",
                "url": "https://www.topchretien.com/podcast/",
                "description": "Podcast francophone de prière et d'encouragement biblique."
            }
        ]
    }


def get_community_updates():
    return [
        {
            "title": "Veillée Helios",
            "date": "dim. 5 octobre",
            "description": "Un temps de louange acoustique et de partage de témoignages au coucher du soleil."
        },
        {
            "title": "Atelier carnet biblique",
            "date": "sam. 11 octobre",
            "description": "Apprends à mettre en page tes notes bibliques avec couleurs et symboles méditatifs."
        },
        {
            "title": "Jeûne & prière",
            "date": "mer. 22 octobre",
            "description": "24h pour intercéder ensemble et rester connectés via un canal dédié."
        }
    ]


@app.route("/")
def landing_page():
    verse = {
        "text": "Ta parole est une lampe à mes pieds, une lumière sur mon sentier.",
        "reference": "Psaume 119:105",
    }
    pathways = [
        {
            "title": "Respirer",
            "description": "Deux minutes de silence et un verset ancré pour poser ton cœur avant d'étudier.",
            "cta": "Commencer",
            "url": url_for("meditation_page"),
        },
        {
            "title": "Explorer",
            "description": "Des guides, livres et vidéos sélectionnés par l'équipe pastorale Helios.",
            "cta": "Découvrir",
            "url": url_for("resources_page"),
        },
        {
            "title": "Rayonner",
            "description": "Une communauté qui prie, sert et se réjouit ensemble dans la Parole vivante.",
            "cta": "Rejoindre",
            "url": url_for("community_page"),
        },
    ]
    highlights = [
        {
            "eyebrow": "Programme de l'aube",
            "title": "7 jours pour redécouvrir les Évangiles",
            "description": "Recevez chaque matin une méditation audio, un plan de lecture et un geste pratique.",
        },
        {
            "eyebrow": "Helios Studio",
            "title": "Cartes versets à imprimer",
            "description": "Une collection douce aux tons ivoire pour mémoriser ensemble la Parole.",
        },
    ]

    return render_template(
        "landing.html",
        verse=verse,
        pathways=pathways,
        highlights=highlights,
    )

@app.route("/meditation", methods=["GET", "POST"])
def meditation_page():
    message = ""
    prompts = [
        "Quel mot ou expression de la Parole attire aujourd'hui ta lumière ?",
        "Qu'est-ce que l'Esprit souligne pour ta saison actuelle ?",
        "Quel pas concret peux-tu poser avant le prochain coucher de soleil ?"
    ]

    if request.method == "POST":
        message = request.form.get("message", "")

    return render_template("meditation.html", prompts=prompts, message=message)

@app.route("/resources")
def resources_page():
    resources = get_resources()
    return render_template("resources.html", resources=resources)

@app.route("/community")
def community_page():
    updates = get_community_updates()
    circles = [
        {
            "name": "Cercle Aube",
            "focus": "Lectio divina en petit groupe, mardi 7h en ligne.",
        },
        {
            "name": "Cercle Horizon",
            "focus": "Étude thématique des prophètes, jeudi 20h en présentiel.",
        },
        {
            "name": "Cercle Sel",
            "focus": "Service solidaire et prières pour la ville, samedi 10h.",
        },
    ]
    return render_template("community.html", updates=updates, circles=circles)

@app.route("/submit-message", methods=["POST"])
def submit_message():
    message = request.form.get("message", "")
    if not message.strip():
        return redirect(url_for("meditation_page"))

    # For now we simply redirect; in a real app we might persist the message.
    return redirect(url_for("meditation_page"))

if __name__ == "__main__":
    app.run(debug=True)

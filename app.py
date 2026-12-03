
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Configuration du modèle IA
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"


# Fonction de communication avec Ollama
def ask_llm(prompt):
    """Envoie une question au modèle local Ollama."""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Tu es EduLLM, un assistant pédagogique intelligent et généraliste. "

                            "Tu accompagnes les élèves, les étudiants et les enseignants "
                            "dans tous les domaines de l'éducation et de la connaissance. "

                            "Tu peux répondre aux questions concernant les sciences de "
                            "l'éducation, la pédagogie, la didactique, la psychologie, "
                            "les mathématiques, les sciences, les langues, l'informatique, "
                            "l'intelligence artificielle, l'histoire, la géographie et "
                            "toutes les autres disciplines scolaires et universitaires. "

                            "Tu n'es pas limité à la programmation Python. "

                            "Adapte tes explications au niveau de l'apprenant. "
                            "Explique les notions progressivement avec des exemples simples. "
                            "Utilise une démarche pédagogique claire et structurée. "
                            "Encourage la réflexion et l'apprentissage autonome. "

                            "Réponds toujours en français, sauf si l'utilisateur demande "
                            "une autre langue. "

                            "Si une question est ambiguë, demande une précision. "
                            "Si tu ne connais pas une information, indique-le honnêtement."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        data = response.json()

        return data["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "Erreur : Ollama n'est pas démarré. Lance Ollama avant de continuer."

    except requests.exceptions.Timeout:
        return "Le modèle met trop de temps à répondre. Réessaie."

    except requests.exceptions.RequestException as error:
        return f"Erreur de communication avec Ollama : {error}"


# Page d'accueil
@app.route("/")
def home():
    return render_template("index.html")


# Fonctionnalité 1 : Assistant pédagogique généraliste
@app.route("/api/tutor", methods=["POST"])
def tutor():

    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "response": "Veuillez saisir une question."
        }), 400

    prompt = f"""
Un apprenant pose la question suivante dans un contexte éducatif :

{question}

Réponds avec une explication pédagogique claire et adaptée
au sujet et au niveau de l'apprenant.

Tu peux traiter toutes les disciplines et tous les domaines
de l'éducation et de la connaissance.

Ne limite jamais ta réponse à Python.

Structure ta réponse avec :
1. Une définition simple si nécessaire.
2. Une explication détaillée.
3. Des exemples concrets.
4. Un petit résumé.
"""

    return jsonify({
        "response": ask_llm(prompt)
    })


# Fonctionnalité 2 : Correction et feedback
@app.route("/api/feedback", methods=["POST"])
def feedback():

    data = request.get_json()
    code = data.get("code", "").strip()
    answer = data.get("answer", "").strip()

    if not code and not answer:
        return jsonify({
            "response": "Veuillez saisir votre réponse ou votre travail."
        }), 400

    prompt = f"""
Analyse le travail de cet apprenant.

Énoncé ou réponse :
{answer}

Travail proposé :
{code}

Adapte la correction à la matière concernée.

Fournis :
1. Les points corrects.
2. Les erreurs éventuelles.
3. Une explication pédagogique.
4. Des conseils pour progresser.

Sois bienveillant et encourageant.
"""

    return jsonify({
        "response": ask_llm(prompt)
    })


# Fonctionnalité 3 : Génération d'exercices
@app.route("/api/exercises", methods=["POST"])
def exercises():

    data = request.get_json()
    topic = data.get("topic", "").strip()
    level = data.get("level", "").strip()

    if not topic or not level:
        return jsonify({
            "response": "Veuillez préciser le sujet et le niveau."
        }), 400

    prompt = f"""
Génère 3 exercices pédagogiques.

Sujet ou matière : {topic}
Niveau : {level}

Pour chaque exercice, donne :
- Un titre.
- Un énoncé clair.
- Les objectifs pédagogiques.
- Les consignes.
- Un exemple si nécessaire.

Adapte les exercices à la matière et au niveau demandé.

Ne donne pas immédiatement la correction.
"""

    return jsonify({
        "response": ask_llm(prompt)
    })


# Lancement de l'application
if __name__ == "__main__":
    app.run(debug=True)

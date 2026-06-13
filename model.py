# model.py

import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------------

with open("data.json", "r", encoding="utf-8") as f:
    QA = json.load(f)

questions = list(QA.keys())
answers = [QA[q] for q in questions]

# ---------------------------------------------------------
# TF-IDF MODEL
# ---------------------------------------------------------

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

# ---------------------------------------------------------
# GET REPLY FUNCTION
# ---------------------------------------------------------

def get_reply(cleaned_text):
    """
    cleaned_text: user text after removing symbols from C program.
    Performs similarity matching on dataset questions.
    """

    # If user sends empty after cleaning → avoid crash.
    if not cleaned_text.strip():
        return "Could you please write your question again?"

    try:
        # Convert user text into vector
        user_vec = vectorizer.transform([cleaned_text])

        # Compute similarity
        sims = cosine_similarity(user_vec, tfidf_matrix)[0]

        best_idx = int(sims.argmax())
        best_score = sims[best_idx]

        # Match threshold (0.30 is good for your dataset)
        if best_score >= 0.30:
            return answers[best_idx]
        else:
            return "Sorry, I couldn't find an exact answer. Please rephrase your question."

    except Exception:
        return "Sorry, something went wrong while processing your question."

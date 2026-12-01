from flask import Flask, jsonify, render_template, request, abort
import random
import pandas as pd
import re
import csv
import os
import json
import base64
from datetime import datetime
from difflib import get_close_matches
from conversation_rules import conversation_rules, default_reply, trans_table

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

# Load dataset
df = pd.read_csv(os.path.join(BASE_DIR, "exercises.csv"))

# dataset for language translate
tf = pd.read_csv(os.path.join(BASE_DIR, "translations.csv"), on_bad_lines="skip")

SAVE_DIR = "/tmp/saved_practice" if os.environ.get("VERCEL") else os.path.join(BASE_DIR, "saved_practice")
os.makedirs(SAVE_DIR, exist_ok=True)


def norm(s):
    return re.sub(r'\s+', ' ', str(s).strip().lower())


tf['eng_norm'] = tf['english'].apply(norm)

phrase_map = {row.eng_norm: (row.kannada, row.transliteration) for _, row in tf.iterrows()}

# Word-level dictionary for fallback
word_map = {}
for _, row in tf.iterrows():
    # break english phrase into words and add mapping if single word
    eng = row.english.strip()
    if len(eng.split()) == 1:
        word_map[norm(eng)] = (row.kannada, row.transliteration)


@app.route("/")
def home():
    return render_template("index.html")  # main page


@app.route("/quiz")
def quiz_page():
    return render_template("quiz.html")   # serves quiz.html


@app.route("/language-translator")
def language_tanslate():
    return render_template("language-translator.html")


@app.route("/dialog-flow")
def dialog_flow():
    # renders the new Kannada-script chatbot UI
    return render_template("dialog-flow.html")


# API endpoint for translator (Part 1)
@app.route("/translate_api", methods=["POST"])
def translate_api():
    data = request.get_json(force=True)
    text = data.get("text", "")
    if not text or not str(text).strip():
        return jsonify({"error": "No input provided"}), 400

    original = str(text).strip()
    lookup = norm(original)

    # 1) Exact phrase match
    if lookup in phrase_map:
        kannada, translit = phrase_map[lookup]
        return jsonify({
            "input": original,
            "mode": "exact_phrase",
            "kannada_script": kannada,
            "kannada_transliteration": translit
        })

    # 2) Partial phrase match - try to find any stored phrase that is contained within input or vice versa
    # prefer longer matches
    matches = []
    for key in phrase_map.keys():
        if key in lookup or lookup in key:
            matches.append(key)
    if matches:
        # choose the longest match (best specificity)
        best = max(matches, key=len)
        kannada, translit = phrase_map[best]
        return jsonify({
            "input": original,
            "mode": "partial_phrase",
            "matched_phrase": best,
            "kannada_script": kannada,
            "kannada_transliteration": translit
        })

    # 3) Word-by-word fallback
    tokens = re.findall(r"\w+|[^\s\w]+", original)  # keep punctuation as tokens
    translated_words = []
    translit_words = []
    unknown_words = []
    for tok in tokens:
        # check if token is pure punctuation -> keep as is
        if re.fullmatch(r"[^\w\s]+", tok):
            translated_words.append(tok)
            translit_words.append(tok)
            continue

        key = norm(tok)
        if key in word_map:
            k, t = word_map[key]
            translated_words.append(k)
            translit_words.append(t)
        else:
            unknown_words.append(tok)
            translated_words.append(tok)
            translit_words.append(tok)

    kannada_script = " ".join(translated_words)
    kannada_transliteration = " ".join(translit_words)

    response = {
        "input": original,
        "mode": "word_by_word",
        "kannada_script": kannada_script,
        "kannada_transliteration": kannada_transliteration,
    }
    if unknown_words:
        response["note"] = "Some words/phrases were not found in the database and were left as-is."
        response["unknown_words"] = unknown_words

    return jsonify(response)


# NEW: dialog_api - dedicated to Kannada script chatbot (Part 2)
@app.route("/dialog_api", methods=["POST"])
def dialog_api():
    """
    Returns Kannada script response (and optionally transliteration).
    Designed for conversational chat UI (dialog-flow.html).
    """
    data = request.get_json(force=True)
    text = data.get("text", "")
    if not text or not str(text).strip():
        return jsonify({"error": "No input provided"}), 400

    original = str(text).strip()
    lookup = norm(original)

    # 1) direct/exact phrase
    if lookup in phrase_map:
        kannada, translit = phrase_map[lookup]
        return jsonify({
            "input": original,
            "mode": "exact_phrase",
            "reply_script": kannada,
            "reply_transliteration": translit
        })

    # 2) partial phrase match (prefer longer)
    matches = [k for k in phrase_map.keys() if k in lookup or lookup in k]
    if matches:
        best = max(matches, key=len)
        kannada, translit = phrase_map[best]
        return jsonify({
            "input": original,
            "mode": "partial_phrase",
            "matched_phrase": best,
            "reply_script": kannada,
            "reply_transliteration": translit
        })

    # 3) word-by-word fallback (construct a polite reply in Kannada script)
    tokens = re.findall(r"\w+|[^\s\w]+", original)
    translated_words = []
    translit_words = []
    unknown_words = []
    for tok in tokens:
        if re.fullmatch(r"[^\w\s]+", tok):
            translated_words.append(tok)
            translit_words.append(tok)
            continue
        key = norm(tok)
        if key in word_map:
            k, t = word_map[key]
            translated_words.append(k)
            translit_words.append(t)
        else:
            unknown_words.append(tok)
            # Leave unknown words as-is (so nothing breaks)
            translated_words.append(tok)
            translit_words.append(tok)

    reply_script = " ".join(translated_words)
    reply_translit = " ".join(translit_words)

    resp = {
        "input": original,
        "mode": "word_by_word",
        "reply_script": reply_script,
        "reply_transliteration": reply_translit
    }
    if unknown_words:
        resp["note"] = "Some words were not found in database and left as-is."
        resp["unknown_words"] = unknown_words

    return jsonify(resp)


@app.route("/exercise")
def exercise():
    row = df.sample(1).iloc[0]   # gives a one-row DataFrame, accesses that single row as a Series
    question = f"What does '{row['kannada_word']}' mean in English?"
    options = row['distractors'].split(",") + [row['english_translation']]
    random.shuffle(options)
    correct = options.index(row['english_translation'])
    return jsonify({
        "question": question,
        "options": options,
        "correct": correct,
        "explanation": f"'{row['kannada_word']}' means '{row['english_translation']}' in English."
    })


KANNADA_ALPHABET = [
    {"id": "a", "char": "ಅ", "name": "a", "example": "ಅಮ್ಮ (amma) — mother"},
    {"id": "aa", "char": "ಆ", "name": "ā", "example": "ಆನೆ (āne) — elephant"},
    {"id": "i", "char": "ಇ", "name": "i", "example": "ಇಲಿ (ili) — rat"},
    {"id": "ii", "char": "ಈ", "name": "ī", "example": "ಈ (ī) — example"},
    {"id": "u", "char": "ಉ", "name": "u", "example": "ಉಡುಪು (uḍupu) — cloth"},
    {"id": "uu", "char": "ಊ", "name": "ū", "example": "ಊಟ (ūṭa) — meal"},
    {"id": "ru", "char": "ಋ", "name": "ṛ", "example": "ಋತು (ṛtu) — season"},
    {"id": "e", "char": "ಎ", "name": "e", "example": "ಎದೆ (ede) — chest"},
    {"id": "ee", "char": "ಏ", "name": "ē", "example": "ಏನ (ēna) — what"},
    {"id": "ai", "char": "ಐ", "name": "ai", "example": "ಐದು (aidu) — five"},
    {"id": "o", "char": "ಒ", "name": "o", "example": "ಒಂಟಿ (oṇṭi) — camel"},
    {"id": "oo", "char": "ಓ", "name": "ō", "example": "ಓದು (ōdu) — read"},
    {"id": "au", "char": "ಔ", "name": "au", "example": "ಔಷಧಿ (auṣadhi) — medicine"},
    # Consonants (core subset)
    {"id": "ka", "char": "ಕ", "name": "ka", "example": "ಕಾಯಿ (kāyi) — fruit"},
    {"id": "kha", "char": "ಖ", "name": "kha", "example": "ಖಡ್ಗ (khaḍga) — sword"},
    {"id": "ga", "char": "ಗ", "name": "ga", "example": "ಗೋವು (gōvu) — cow"},
    {"id": "gha", "char": "ಘ", "name": "gha", "example": "ಘಂಟೆ (ghaṇṭe) — bell"},
    {"id": "nga", "char": "ಙ", "name": "ṅa", "example": "ಙ (rare)"},
    {"id": "ca", "char": "ಚ", "name": "ca", "example": "ಚಿಕ್ಕ (cikka) — small"},
    {"id": "cha", "char": "ಛ", "name": "cha", "example": "ಛತ್ರ (chhatra) — umbrella"},
    {"id": "ja", "char": "ಜ", "name": "ja", "example": "ಜೀನು (jīnu) — garment"},
    {"id": "jha", "char": "ಝ", "name": "jha", "example": "ಝಾಲ (jhaala) — net"},
    {"id": "nya", "char": "ಞ", "name": "ña", "example": "ಞ (rare)"},
    {"id": "tta", "char": "ಟ", "name": "ṭa", "example": "ಟಬ (ṭaba) — example"},
    {"id": "ttha", "char": "ಠ", "name": "ṭha", "example": "ಠ (rare)"},
    {"id": "dda", "char": "ಡ", "name": "ḍa", "example": "ಡ (example)"},
    {"id": "ddha", "char": "ಢ", "name": "ḍha", "example": "ಢ (rare)"},
    {"id": "nna", "char": "ಣ", "name": "ṇa", "example": "ಣ (rare)"},
    {"id": "ta", "char": "ತ", "name": "ta", "example": "ತಾಯಿ (tāyi) — mother"},
    {"id": "tha", "char": "ಥ", "name": "tha", "example": "ಥ (example)"},
    {"id": "da", "char": "ದ", "name": "da", "example": "ದಾರಿ (dāri) — path"},
    {"id": "dha", "char": "ಧ", "name": "dha", "example": "ಧರ್ಮ (dharma) — duty"},
    {"id": "na", "char": "ನ", "name": "na", "example": "ನರಿ (nari) — fox"},
    {"id": "pa", "char": "ಪ", "name": "pa", "example": "ಪತ್ರ (patra) — letter"},
    {"id": "pha", "char": "ಫ", "name": "pha", "example": "ಫೋಟೋ (phōṭō) — photo"},
    {"id": "ba", "char": "ಬ", "name": "ba", "example": "ಬೆಟ್ಟ (beṭṭa) — hill"},
    {"id": "bha", "char": "ಭ", "name": "bha", "example": "ಭಕ್ಷ್ಯ (bhakṣya) — food"},
    {"id": "ma", "char": "ಮ", "name": "ma", "example": "ಮನುಷ್ಯ (manuṣya) — person"},
    {"id": "ya", "char": "ಯ", "name": "ya", "example": "ಯಾನ (yāna) — vehicle"},
    {"id": "ra", "char": "ರ", "name": "ra", "example": "ರಾತ್ರಿ (rātri) — night"},
    {"id": "la", "char": "ಲ", "name": "la", "example": "ಲೋಕ (lōka) — world"},
    {"id": "va", "char": "ವ", "name": "va", "example": "ವಿದ್ಯುತ್ (vidyut) — electricity"},
    {"id": "sha", "char": "ಶ", "name": "śa", "example": "ಶಕ್ತಿ (śakti) — strength"},
    {"id": "ssa", "char": "ಷ", "name": "ṣa", "example": "ಷಟ್ಕೋನ (ṣaṭkōna) — hexagon"},
    {"id": "sa", "char": "ಸ", "name": "sa", "example": "ಸೂರ್ಯ (sūrya) — sun"},
    {"id": "ha", "char": "ಹ", "name": "ha", "example": "ಹಸು (hasu) — cow"},
    {"id": "lla", "char": "ಳ", "name": "ḷa", "example": "ಳ (rare)"},
    {"id": "ksha", "char": "ಕ್ಷ", "name": "kṣa", "example": "ಕ್ಷಮೆ (kṣame) — pardon"},
    {"id": "jnya", "char": "ಜ್ಞ", "name": "jña", "example": "ಜ್ಞಾನ (jñāna) — knowledge"}
]


@app.route('/trainer')
def trainer():
    return render_template('trainer.html')


@app.route('/api/alphabet')
def alphabet():
    return jsonify(KANNADA_ALPHABET)


# --- Transliteration Kannada -> English letters ---
def transliterate_kannada_to_english(text):
    result = ""
    for char in text:
        if char in trans_table:
            result += trans_table[char]
        else:
            result += char
    return result


def get_bot_reply(user_input):
    transliterated_input = transliterate_to_english(user_input).strip()

    if transliterated_input in conversation_rules:
        return conversation_rules[transliterated_input]()
    else:
        return default_reply()


memory = {
    "name": None,
    "mood": None,
    "last_topic": None
}


def transliterate_to_english(text):
    result = ""
    for char in text:
        result += trans_table.get(char, char)
    return result.lower()


def remember_name(message):
    words = message.lower().split()

    if "hesaru" in words:
        try:
            index = words.index("hesaru")
            if index + 1 < len(words):
                memory["name"] = words[index + 1]
                return f"Sari {memory['name']}! Nimma hesaru nenapadide 😊"
        except Exception:
            pass

    if "name" in words and "is" in words:
        try:
            index = words.index("is")
            if index + 1 < len(words):
                memory["name"] = words[index + 1]
                return f"Nimma hesaru {memory['name']} anta tilkonde 😊"
        except Exception:
            pass

    return None


def remember_mood(message):
    if "happy" in message or "santosha" in message:
        memory["mood"] = "happy"
        return "Nice! Nimge santosha ide anta gothaytu 😄"

    if "sad" in message or "bejaru" in message:
        memory["mood"] = "sad"
        return "Ayyo! Nimge bejaru ide ansta… nanu illi iddini."

    if "stress" in message:
        memory["mood"] = "stress"
        return "Deep breath madi… support beku andre heli 😊"

    return None


@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").lower()

    name_reply = remember_name(user_msg)
    if name_reply:
        return jsonify({"reply": name_reply})

    mood_reply = remember_mood(user_msg)
    if mood_reply:
        return jsonify({"reply": mood_reply})

    if "who am i" in user_msg or "nanu yaaru" in user_msg:
        if memory["name"]:
            return jsonify({"reply": f"Neevu {memory['name']} maga! 😊"})
        else:
            return jsonify({"reply": "Nanige nimma hesaru gothilla… heli nodona?"})

    for key in conversation_rules:
        if key in user_msg:
            memory["last_topic"] = key
            rule = conversation_rules[key]
            reply = rule() if callable(rule) else rule

            if memory["name"]:
                reply = reply.replace("Namaskara!", f"Namaskara {memory['name']}!")

            if memory["mood"] == "sad":
                reply += " (Nimge swalpa upset ide ansta… nanu illi iddini.)"
            elif memory["mood"] == "happy":
                reply += " Nim happiness nodi tumba khushi!"

            return jsonify({"reply": reply})

    return jsonify({"reply": default_reply()})


if __name__ == "__main__":
    app.run(debug=True)

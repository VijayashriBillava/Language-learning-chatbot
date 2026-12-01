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

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)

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
        # check if token is pure punctuation → keep as is
        if re.

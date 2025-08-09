import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

st.set_page_config(page_title="PhishGuard Lite", page_icon="🛡️", layout="centered")
st.title("🛡️ PhishGuard Lite – Phishing Message Detector (Demo)")

st.write(
    "Paste a message below to see a quick **phishing vs legit** prediction. "
    "This is a **class demo** trained on a tiny sample dataset."
)

@st.cache_data
def load_data():
    df = pd.read_csv("emails_sample.csv")
    df = df.dropna().reset_index(drop=True)
    return df

@st.cache_resource
def train_model(df):
    X = df["text"].astype(str)
    y = df["label"].astype(str)
    vectorizer = TfidfVectorizer(max_features=2000, ngram_range=(1,2), stop_words="english")
    X_vec = vectorizer.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42, stratify=y
    )
    clf = LogisticRegression(max_iter=200, class_weight="balanced")
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_test, y_pred, labels=["phishing", "legit"])
    metrics = {
        "accuracy": round(report["accuracy"], 3),
        "phishing_recall": round(report.get("phishing", {}).get("recall", 0.0), 3),
        "legit_recall": round(report.get("legit", {}).get("recall", 0.0), 3),
        "cm": cm.tolist(),
        "counts": df["label"].value_counts().to_dict(),
    }
    return vectorizer, clf, metrics

df = load_data()
vectorizer, clf, metrics = train_model(df)

with st.expander("📊 Model Metrics (demo dataset)", expanded=False):
    st.write(f"**Accuracy:** {metrics['accuracy']}")
    st.write(f"**Recall – phishing:** {metrics['phishing_recall']}")
    st.write(f"**Recall – legit:** {metrics['legit_recall']}")
    st.write("**Class distribution:**", metrics["counts"])
    st.write("**Confusion Matrix** (rows=true, cols=pred) for ['phishing','legit']:")
    st.write(metrics["cm"])

st.subheader("🔍 Try it")
user_text = st.text_area("Paste email/message text", height=160, placeholder="Paste text here...")
if st.button("Predict"):
    if not user_text.strip():
        st.warning("Please paste some text.")
    else:
        x = vectorizer.transform([user_text])
        pred = clf.predict(x)[0]
        proba = clf.predict_proba(x)[0]
        classes = clf.classes_
        conf = dict(zip(classes, np.round(proba, 3)))
        if pred == "phishing":
            st.error(f"**Prediction:** {pred}")
        else:
            st.success(f"**Prediction:** {pred}")
        st.write("**Confidence:**", conf)

st.caption(
    "Privacy: Inputs are processed in memory for demo only and not retained. "
    "Do **not** paste personal, confidential, or regulated data."
)

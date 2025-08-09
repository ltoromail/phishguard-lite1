# PhishGuard Lite – Project Report

## 1. Project Objectives
**Primary goals:** Provide a working phishing‑detection demo with a public URL; allow simple paste‑text testing; show basic model metrics.
**Expected outcomes:** Streamlit app URL, GitHub repo, screenshots, short write‑up.

**Specific Cybersecurity & IT Needs Addressed**
- Demonstrates ML applied to phishing detection
- Awareness of common phishing patterns
- Covers preprocessing, TF‑IDF, Logistic Regression

## 2. Stakeholders / Roles
- Student developer: build, deploy, document
- Instructor/TA: evaluate
- Classmates: try the app, give feedback

## 3. Scope
**In‑scope:** binary classification, paste‑text UI, basic metrics, free hosting.
**Out‑of‑scope:** inbox integration, enterprise quarantine, production accuracy.

**Deliverables:** repo, live URL, screenshots, this report.
**Boundaries:** demo only; tiny dataset.

## 4. Code & Dependencies
- `streamlit_app.py` (UI + model)
- `emails_sample.csv`
- `requirements.txt` (streamlit, scikit‑learn, pandas, numpy)

## 5. Implementation
**Hardware:** Streamlit Cloud (free tier).  
**Libraries:** scikit‑learn, pandas, numpy, streamlit.

## 6. Review & Testing
- Paste 5 phishing‑style texts → expect phishing
- Paste 5 normal texts → expect legit
- Open metrics panel → confirm accuracy/recall/confusion matrix renders

## 7. Documentation
- README for setup/deploy, code comments, screenshots

## 8. Training & Handover
- User: Open URL → paste text → Predict
- Maintainer: edit code in GitHub → Streamlit redeploys automatically
- Do‑not‑do: do not paste sensitive data; not production‑grade

## 9. Compliance & Privacy
- No data stored; inputs processed in memory
- Advise users not to paste PII/PHI

## 10. UAT
- 3 users × 5 predictions each; success = app loads, predictions shown, metrics visible.

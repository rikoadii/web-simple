from flask import Flask, request, jsonify, render_template
from joblib import load
import numpy as np
import traceback

app = Flask(__name__)

model_stress = load("./models/svm_smote_stress_best.joblib")
model_depr   = load("./models/svm_smote_depression_best.joblib")
model_anx    = load("./models/svm_smote_anxiety_best.joblib")

FEAT_STRESS = ['Q1','Q6','Q8','Q11','Q12','Q14','Q18']
FEAT_DEPR   = ['Q3','Q5','Q10','Q13','Q16','Q17','Q21']
FEAT_ANX    = ['Q2','Q4','Q7','Q9','Q15','Q19','Q20']

def _prepare_row(payload, feature_order):
    if isinstance(payload, dict):
        try:
            row = [float(payload[q]) for q in feature_order]
        except KeyError as e:
            raise ValueError(f"Missing feature: {e.args[0]}. Required: {feature_order}")
    elif isinstance(payload, list):
        if len(payload) != len(feature_order):
            raise ValueError(f"Expected {len(feature_order)} values in order {feature_order}")
        row = [float(v) for v in payload]
    else:
        raise ValueError("Payload must be a dict of {Q: value} or a list of numbers.")
    if any((v < 0 or v > 3) for v in row):
        raise ValueError("All item values must be in [0, 3] (0=Tidak Pernah ... 3=Sangat Sering).")
    return np.array([row], dtype=float)

def _predict(model, row):
    label = model.predict(row)[0]
    proba_map = None
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(row)[0]
        try:
            classes = model.named_steps['svm'].classes_
        except Exception:
            classes = getattr(model, "classes_", None)
        if classes is not None:
            proba_map = {str(c): float(p) for c, p in zip(classes, probs)}
    return str(label), proba_map

def _handle_predict(model, feature_order):
    try:
        payload = request.get_json(force=True, silent=False)
        row = _prepare_row(payload, feature_order)
        label, proba = _predict(model, row)
        return jsonify({"ok": True, "predicted_label": label, "probabilities": proba})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e), "trace": traceback.format_exc()}), 400

@app.route("/predict/stress", methods=["POST"])
def predict_stress():
    return _handle_predict(model_stress, FEAT_STRESS)

@app.route("/predict/depression", methods=["POST"])
def predict_depression():
    return _handle_predict(model_depr, FEAT_DEPR)

@app.route("/predict/anxiety", methods=["POST"])
def predict_anxiety():
    return _handle_predict(model_anx, FEAT_ANX)

@app.route("/predict/mental-health", methods=["POST"])
def predict_mental_health():
    try:
        payload = request.get_json(force=True, silent=False)
        
        # Prepare data for each model
        stress_data = {q: payload[q] for q in FEAT_STRESS if q in payload}
        depression_data = {q: payload[q] for q in FEAT_DEPR if q in payload}
        anxiety_data = {q: payload[q] for q in FEAT_ANX if q in payload}
        
        # Get predictions from each model
        stress_row = _prepare_row(stress_data, FEAT_STRESS)
        depression_row = _prepare_row(depression_data, FEAT_DEPR)
        anxiety_row = _prepare_row(anxiety_data, FEAT_ANX)
        
        stress_label, stress_proba = _predict(model_stress, stress_row)
        depression_label, depression_proba = _predict(model_depr, depression_row)
        anxiety_label, anxiety_proba = _predict(model_anx, anxiety_row)
        
        return jsonify({
            "ok": True,
            "predictions": {
                "stress": {
                    "predicted_label": stress_label,
                    "probabilities": stress_proba
                },
                "depression": {
                    "predicted_label": depression_label,
                    "probabilities": depression_proba
                },
                "anxiety": {
                    "predicted_label": anxiety_label,
                    "probabilities": anxiety_proba
                }
            }
        })
    except Exception as e:
        return jsonify({"ok": False, "error": str(e), "trace": traceback.format_exc()}), 400

@app.route("/", methods=["GET"])
def root():
    return render_template('index.html')

@app.route("/api", methods=["GET"])
def api_info():
    return {
        "message": "DASS-21 SVM API",
        "endpoints": {
            "POST /predict/stress":   FEAT_STRESS,
            "POST /predict/depression": FEAT_DEPR,
            "POST /predict/anxiety": FEAT_ANX,
        },
        "note": "Kirim JSON berisi nilai item 0-3 (dict {Q: nilai} atau list sesuai urutan)."
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
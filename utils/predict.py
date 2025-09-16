
import joblib
import numpy as np

def load_model(path='model/model.pkl'):
    return joblib.load(path)

def predict_with_explanation(model, features):
    # model expects a fixed order of features
    order = ['age','systolic','heart_rate','oxygen','fever','cough','breathless','sore_throat','fatigue']
    x = np.array([features[k] for k in order], dtype=float).reshape(1,-1)
    probs = model.predict_proba(x)[0]
    classes = model.classes_.tolist()
    prob_dict = {c: float(p) for c,p in zip(classes, probs)}
    pred = classes[int(probs.argmax())]
    # simple explanation: top 3 feature importances * feature value sign
    importances = getattr(model, 'feature_importances_', None)
    if importances is None:
        explanation = 'Model has no feature_importances_ available.'
    else:
        # show top features contributing (positive correlation assumed)
        idxs = np.argsort(importances)[::-1][:3]
        feats = [order[i] for i in idxs]
        explanation = 'Top influencing features: ' + ', '.join(f"{f} (importance={importances[i]:.3f})" for i in idxs)
    return pred, prob_dict, explanation

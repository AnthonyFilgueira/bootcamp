"""Track a reproducible scikit-learn baseline with MLflow."""
import os
import tempfile
from pathlib import Path

import joblib
import mlflow
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, roc_auc_score

X, y = make_classification(n_samples=1800, n_features=14, n_informative=7,
                           weights=[0.8, 0.2], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)
model = RandomForestClassifier(n_estimators=250, min_samples_leaf=3,
                               class_weight="balanced", random_state=42)

# SQLite is the supported local tracking backend; override for a shared server.
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "sqlite:///mlflow.db"))
mlflow.set_experiment("innodit-ai-tabular-baseline")
with mlflow.start_run():
    model.fit(X_train, y_train)
    prediction = model.predict(X_test)
    probability = model.predict_proba(X_test)[:, 1]
    f1 = f1_score(y_test, prediction)
    auc = roc_auc_score(y_test, probability)
    mlflow.log_params({"n_estimators": 250, "min_samples_leaf": 3,
                       "class_weight": "balanced", "random_state": 42})
    mlflow.log_metrics({"f1": f1, "roc_auc": auc})

    # Log the trusted, locally trained estimator as a plain artifact. This
    # avoids MLflow's model-loader trust policy for sklearn's internal Tree type.
    with tempfile.TemporaryDirectory(prefix="innodit-mlflow-model-") as tmp:
        model_path = Path(tmp) / "random-forest-baseline.joblib"
        joblib.dump(model, model_path)
        mlflow.log_artifact(str(model_path), artifact_path="model-artifact")
    print({"f1": f1, "roc_auc": auc})

"""Track a reproducible scikit-learn baseline with MLflow."""
import mlflow
import mlflow.sklearn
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
    mlflow.sklearn.log_model(model, artifact_path="random-forest-baseline")
    print({"f1": f1, "roc_auc": auc})

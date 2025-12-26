from xgboost import XGBClassifier

def train_model(X_train, y_train):
    model = XGBClassifier(
        n_estimators=200,
        max_depth=4,
        learning_rate=0.05,
        eval_metric="logloss"
    )
    model.fit(X_train, y_train)
    return model
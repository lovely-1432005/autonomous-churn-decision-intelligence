import pandas as pd

def predict(model, scaler, input_data):
    df = pd.DataFrame([input_data])
    df_scaled = scaler.transform(df)
    prob = model.predict_proba(df_scaled)[0][1]
    return round(prob, 3)
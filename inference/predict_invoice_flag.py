import joblib
import pandas as pd

MODEL_PATH = "models/predict_flag_invoice.pkl"
SCALER_PATH = "models/scaler.pkl"

# features used by the trained model
FEATURES = [
    "invoice_quantity",
    "invoice_dollars",
    "Freight",
    "total_item_quantity",
    "total_item_dollars",
]

def load_model(model_path: str = MODEL_PATH):
    """
    Load trained classifier model,
    """
    try:
        return joblib.load(model_path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Model file not found at: {model_path}")

def predict_invoice_flag(input_data):
    """
    Predict invoice flag for new vendor invoices.
    
    Parameters
    ----------
    input_data : dict
    
    Returns
    -------
    pd.DataFrame with predicted flag
    """
    model = load_model()

    # load scaler
    try:
        scaler = joblib.load(SCALER_PATH)
    except FileNotFoundError:
        raise FileNotFoundError(f"Scaler file not found at: {SCALER_PATH}")

    raw_df = pd.DataFrame(input_data)

    # support common input keys mapping (e.g., Dollars -> invoice_dollars)
    col_map = {
        "Dollars": "invoice_dollars",
        "invoice_dollars": "invoice_dollars",
        "Quantity": "invoice_quantity",
        "invoice_quantity": "invoice_quantity",
        "Freight": "Freight",
    }

    features_df = pd.DataFrame()
    for feat in FEATURES:
        # if user supplied a mapped key, use it; else default to 0
        src_cols = [k for k, v in col_map.items() if v == feat]
        val = 0
        for c in src_cols:
            if c in raw_df.columns:
                val = raw_df[c]
                break
        # if val is a scalar, make it a Series aligned to raw_df length
        if not hasattr(val, "__len__") or isinstance(val, str):
            val = [val] * len(raw_df)
        features_df[feat] = pd.Series(val)

    # ensure column order
    features_df = features_df[FEATURES]

    # scale and predict
    X_scaled = scaler.transform(features_df)
    preds = model.predict(X_scaled)

    out = raw_df.copy()
    out["Predicted_Flag"] = pd.Series(preds).astype(int)
    return out

if __name__ == "__main__":
    
    #Example inference run (local testing)
    sample_data = {
        "Dollars": [18],
        "Quantity": [1],
        "Freight": [0.0]
    }
    
    prediction = predict_invoice_flag(sample_data)
    print(prediction)
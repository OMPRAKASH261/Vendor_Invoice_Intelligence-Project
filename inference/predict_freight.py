import joblib
import pandas as pd

MODEL_PATH = "models/predict_freight_model.pkl"

def load_model(model_path: str = MODEL_PATH):
    """Load trained freight cost prediction model.

    Attempts the primary `models/` path first, then falls back to
    `freight_cost_prediction/models/` if needed.
    """
    fallback_path = "freight_cost_prediction/models/predict_freight_model.pkl"
    try:
        return joblib.load(model_path)
    except FileNotFoundError:
        try:
            return joblib.load(fallback_path)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Model file not found at: {model_path} or {fallback_path}"
            )

def predict_freight_cost(input_data):
    """
    Predict freight cost for new vendor invoices.
    
    Parameters
    
    ----------
    input_data : dict
    
    Returns
    -------
    pd.Dataframe with predicted freight cost
    """
    model = load_model()
    input_df = pd.DataFrame(input_data)
    preds = model.predict(input_df)
    input_df['Predicted_Freight'] = pd.Series(preds).round(2)
    return input_df

if __name__ == "__main__":
    
    # Example inference run (local testing)
    sample_data = {
        "Dollars": [18500,9000,3000,200]
    }
    
    prediction = predict_freight_cost(sample_data)
    print(prediction)
    
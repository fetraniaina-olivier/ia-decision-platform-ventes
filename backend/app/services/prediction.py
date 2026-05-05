import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_sales(data):
    df = pd.DataFrame(data)

    if len(df) < 2:
        return {"error": "Not enough data"}

    df["index"] = range(len(df))

    X = df[["index"]]
    y = df["quantity"]

    model = LinearRegression()
    model.fit(X, y)

    next_index = [[len(df)]]
    prediction = model.predict(next_index)

    return float(prediction[0])
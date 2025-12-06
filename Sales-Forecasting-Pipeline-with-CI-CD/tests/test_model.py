from sklearn.linear_model import LinearRegression
from src.model import train_model

def test_train_model():
    X = [[1], [2], [3]]
    y = [2, 4, 6]
    model = train_model(X, y)
    assert isinstance(model, LinearRegression)

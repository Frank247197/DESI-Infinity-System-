"""ATLAS CS Lab - Linear Regression (v6.2.0)."""
from typing import List
VERSION = "6.2.0"

class LinearRegression:
    def __init__(self) -> None:
        self.slope = 0.0
        self.intercept = 0.0

    def fit(self, x: List[float], y: List[float]) -> None:
        if len(x) != len(y) or len(x) == 0:
            raise ValueError("X and Y must be same length and non-empty.")
            
        n = len(x)
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        
        # Calculate slope (m)
        numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
        denominator = sum((xi - mean_x) ** 2 for xi in x)
        
        if denominator == 0:
            raise ValueError("Cannot fit vertical line.")
            
        self.slope = numerator / denominator
        self.intercept = mean_y - (self.slope * mean_x)

    def predict(self, x: float) -> float:
        return round((self.slope * x) + self.intercept, 4)

def self_test() -> bool:
    # y = 2x + 1
    X = [1.0, 2.0, 3.0]
    Y = [3.0, 5.0, 7.0]
    
    model = LinearRegression()
    model.fit(X, Y)
    
    assert model.slope == 2.0
    assert model.intercept == 1.0
    assert model.predict(4.0) == 9.0
    print("linear_regression: OK")
    return True

if __name__ == "__main__": self_test()

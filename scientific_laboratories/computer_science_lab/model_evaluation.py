"""Evaluation metrics for binary classification models."""

import math


class ModelEvaluation:

    @staticmethod
    def _validate(actual, predicted):
        if len(actual) != len(predicted) or not actual:
            raise ValueError("Inputs must have equal non-zero length.")

        if any(value not in (0, 1) for value in actual):
            raise ValueError("Actual labels must be 0 or 1.")

        if any(value not in (0, 1) for value in predicted):
            raise ValueError("Predictions must be 0 or 1.")

    @staticmethod
    def classification(actual, predicted):
        ModelEvaluation._validate(actual, predicted)

        tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
        tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
        fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
        fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))

        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0

        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall else 0.0
        )

        return {
            "accuracy": (tp + tn) / len(actual),
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "true_positive": tp,
            "true_negative": tn,
            "false_positive": fp,
            "false_negative": fn,
        }

    @staticmethod
    def brier_score(actual, probabilities):
        if len(actual) != len(probabilities) or not actual:
            raise ValueError("Inputs must have equal non-zero length.")

        if any(value not in (0, 1) for value in actual):
            raise ValueError("Labels must be binary.")

        if any(
            not isinstance(p, (int, float))
            or isinstance(p, bool)
            or not math.isfinite(p)
            or not 0 <= p <= 1
            for p in probabilities
        ):
            raise ValueError("Probabilities must be between 0 and 1.")

        return sum(
            (p - a) ** 2
            for a, p in zip(actual, probabilities)
        ) / len(actual)

    def health_check(self):
        result = self.classification([1, 0], [1, 0])
        return result["accuracy"] == 1.0

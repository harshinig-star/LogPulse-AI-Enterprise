import joblib

class LogPulsePredictor:

    def __init__(self):

        self.model = joblib.load("ml/model.pkl")
        self.vectorizer = joblib.load("ml/vectorizer.pkl")

    def predict(self, log):

        X = self.vectorizer.transform([log])

        prediction = self.model.predict(X)

        score = self.model.decision_function(X)

        if prediction[0] == -1:
            return "🚨 ANOMALY", score[0]
        else:
            return "✅ NORMAL", score[0]


if __name__ == "__main__":

    predictor = LogPulsePredictor()

    log = "<USER> performed PushEvent on <REPO>"

    result, score = predictor.predict(log)

    print(result)
    print("Score:", round(score,4))
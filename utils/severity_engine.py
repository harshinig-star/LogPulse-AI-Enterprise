class SeverityEngine:

    def get_severity(self, prediction, score):

        if prediction == "✅ NORMAL":
            return "LOW"

        if score <= -0.20:
            return "CRITICAL"

        elif score <= -0.10:
            return "HIGH"

        else:
            return "MEDIUM"
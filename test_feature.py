from preprocessing.feature_engine import FeatureEngine

engine = FeatureEngine()

event = {

    "actor":"github-actions[bot]",

    "repo":"tensorflow/tensorflow",

    "event":"PushEvent"

}

print(engine.extract(event))
from database.database import Database

db = Database()

event_id = db.insert_event(
    "2026-07-05 09:30:00",
    "github-actions[bot]",
    "tensorflow/tensorflow",
    "PushEvent",
    "<USER> performed PushEvent on <REPO>"
)

db.insert_prediction(
    event_id,
    "NORMAL",
    0.21,
    "LOW",
    27.5
)

print("Database OK!")
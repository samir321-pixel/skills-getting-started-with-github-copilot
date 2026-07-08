from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_signup_adds_participant_to_activity():
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"
    original_participants = activities[activity_name]["participants"][:]

    try:
        response = client.post(
            f"/activities/{activity_name}/signup?email={email}"
        )

        assert response.status_code == 200
        assert response.json()["message"] == f"Signed up {email} for {activity_name}"
        assert email in activities[activity_name]["participants"]
    finally:
        activities[activity_name]["participants"] = original_participants


def test_unregister_participant_removes_email_from_activity():
    activity_name = "Chess Club"
    email = "student@mergington.edu"
    original_participants = activities[activity_name]["participants"][:]

    try:
        if email not in activities[activity_name]["participants"]:
            activities[activity_name]["participants"].append(email)

        response = client.post(
            f"/activities/{activity_name}/unregister?email={email}"
        )

        assert response.status_code == 200
        assert response.json()["message"] == f"Unregistered {email} from {activity_name}"
        assert email not in activities[activity_name]["participants"]
    finally:
        activities[activity_name]["participants"] = original_participants

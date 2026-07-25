import json
import requests
from flask import Flask

# Replace the text below with the WMATA API key used in Module 7.
# Keep the quotation marks around the key.
WMATA_API_KEY = "d7aa695690744ebcb33e4a683255d35b"
INCIDENTS_URL = "https://api.wmata.com/Incidents.svc/json/ElevatorIncidents"
headers = {"api_key": WMATA_API_KEY, "Accept": "*/*"}

################################################################################

app = Flask(__name__)


# Get incidents by machine type (elevators/escalators).
# The corresponding field in the WMATA response is called "UnitType".
@app.route("/incidents/<unit_type>", methods=["GET"])
def get_incidents(unit_type):
    # Create an empty list for the filtered results.
    incidents = []

    # Use requests to call the WMATA Incidents API and convert its response
    # from JSON into Python objects.
    response = requests.get(INCIDENTS_URL, headers=headers)
    response_json = response.json()

    # Translate the plural URL parameter into the uppercase value used by
    # WMATA in the UnitType field.
    requested_unit_type = ""
    if unit_type == "elevators":
        requested_unit_type = "ELEVATOR"
    if unit_type == "escalators":
        requested_unit_type = "ESCALATOR"

    # The WMATA response stores all elevator and escalator incidents together
    # inside the ElevatorIncidents list.
    all_incidents = response_json["ElevatorIncidents"]

    for current_incident in all_incidents:
        if current_incident["UnitType"] == requested_unit_type:
            incident = {
                "StationCode": current_incident["StationCode"],
                "StationName": current_incident["StationName"],
                "UnitName": current_incident["UnitName"],
                "UnitType": current_incident["UnitType"]
            }
            incidents.append(incident)

    # Flask sends this JSON string back to the endpoint caller.
    return json.dumps(incidents)


if __name__ == "__main__":
    app.run(debug=True)
import json
import unittest
import wmata_api


class WMATATest(unittest.TestCase):

    def setUp(self):
        wmata_api.app.config["TESTING"] = True
        self.client = wmata_api.app.test_client()

    def test_http_success(self):
        escalator_response = self.client.get("/incidents/escalators")
        elevator_response = self.client.get("/incidents/elevators")

        self.assertEqual(escalator_response.status_code, 200)
        self.assertEqual(elevator_response.status_code, 200)

    def test_required_fields(self):
        endpoint_paths = [
            "/incidents/escalators",
            "/incidents/elevators"
        ]

        for endpoint_path in endpoint_paths:
            response = self.client.get(endpoint_path)
            incidents = json.loads(response.get_data(as_text=True))

            for incident in incidents:
                self.assertIn("StationCode", incident)
                self.assertIn("StationName", incident)
                self.assertIn("UnitName", incident)
                self.assertIn("UnitType", incident)

    def test_escalators(self):
        response = self.client.get("/incidents/escalators")
        incidents = json.loads(response.get_data(as_text=True))

        for incident in incidents:
            self.assertEqual(incident["UnitType"], "ESCALATOR")

    def test_elevators(self):
        response = self.client.get("/incidents/elevators")
        incidents = json.loads(response.get_data(as_text=True))

        for incident in incidents:
            self.assertEqual(incident["UnitType"], "ELEVATOR")


if __name__ == "__main__":
    unittest.main()
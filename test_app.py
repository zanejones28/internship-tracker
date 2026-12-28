import unittest
import tempfile
import os
import app


class TrackerTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_database = app.DATABASE
        app.DATABASE = os.path.join(self.temp_dir.name, "test.db")

        app.app.config["TESTING"] = True
        self.client = app.app.test_client()
        app.init_db()

    def tearDown(self):
        app.DATABASE = self.original_database
        self.temp_dir.cleanup()

    def add_application(self):
        return self.client.post("/add", data={
            "company": "Test Company",
            "position": "Software Intern",
            "location": "Irvine",
            "application_date": "2026-12-26",
            "status": "Applied",
            "deadline": "",
            "job_link": "",
            "interview_date": ""
        })

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_add_application(self):
        self.add_application()
        response = self.client.get("/")
        self.assertIn(b"Test Company", response.data)

    def test_edit_application(self):
        self.add_application()

        self.client.post("/edit/1", data={
            "company": "Updated Company",
            "position": "Software Intern",
            "location": "Irvine",
            "application_date": "2026-12-26",
            "status": "Interview",
            "deadline": "",
            "job_link": "",
            "interview_date": "2027-01-05"
        })

        response = self.client.get("/")
        self.assertIn(b"Updated Company", response.data)
        self.assertIn(b"2027-01-05", response.data)

    def test_delete_application(self):
        self.add_application()
        self.client.post("/delete/1")

        response = self.client.get("/")
        self.assertNotIn(b"Test Company", response.data)

    def test_filter_applications(self):
        self.add_application()

        response = self.client.get("/?status=Interview")
        self.assertNotIn(b"Test Company", response.data)

        response = self.client.get("/?status=Applied")
        self.assertIn(b"Test Company", response.data)

    def test_invalid_status(self):
        response = self.client.post("/add", data={
            "company": "Test Company",
            "position": "Intern",
            "application_date": "2026-12-26",
            "status": "Invalid"
        })

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
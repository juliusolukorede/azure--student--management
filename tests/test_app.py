import tempfile
import unittest
from pathlib import Path

from src.app import connect_db, create_app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        database_path = Path(self.temp_dir.name) / "test.db"
        self.app = create_app(
            {
                "TESTING": True,
                "DATABASE": str(database_path),
            }
        )
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_dashboard_returns_empty_totals(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Total Students", response.data)
        self.assertIn(b"Total Courses", response.data)
        self.assertIn(b"Total Results", response.data)

    def test_student_submission_is_saved(self):
        response = self.client.post(
            "/students",
            data={
                "first_name": "Ada",
                "last_name": "Lovelace",
                "email": "ada@example.com",
            },
        )

        self.assertEqual(response.status_code, 302)
        with connect_db(self.app) as db:
            student_count = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        self.assertEqual(student_count, 1)


if __name__ == "__main__":
    unittest.main()

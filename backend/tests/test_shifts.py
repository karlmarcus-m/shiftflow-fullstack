import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from fastapi.testclient import TestClient


class ShiftAPITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp_dir = cls.enterClassContext(TemporaryDirectory())
        database_path = Path(temp_dir) / "shifts.db"

        with patch.dict(os.environ, {"DATABASE_URL": f"sqlite:///{database_path.as_posix()}"}):
            from main import app, engine

        cls.addClassCleanup(engine.dispose)
        cls.client = cls.enterClassContext(TestClient(app))

    def setUp(self):
        self.shift = {
            "title": "Morning shift",
            "date": "2027-01-15",
            "start_time": "08:00:00",
            "end_time": "16:00:00",
            "notes": "Open the office",
        }

    def test_create_shift_and_read_it_back(self):
        response = self.client.post("/api/shifts", json=self.shift)

        self.assertEqual(response.status_code, 201)
        saved_shift = response.json()
        self.assertIsInstance(saved_shift["id"], int)
        self.assertEqual(saved_shift, {"id": saved_shift["id"], **self.shift})

        response = self.client.get("/api/shifts")
        self.assertEqual(response.status_code, 200)
        self.assertIn(saved_shift, response.json())

    def test_reject_end_time_at_or_before_start_time(self):
        existing_shifts = self.client.get("/api/shifts").json()

        for end_time in ("08:00:00", "07:59:00"):
            with self.subTest(end_time=end_time):
                response = self.client.post(
                    "/api/shifts", json={**self.shift, "end_time": end_time}
                )

                self.assertEqual(response.status_code, 400)
                self.assertEqual(
                    response.json(), {"detail": "End time must be after start time"}
                )

        response = self.client.get("/api/shifts")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), existing_shifts)

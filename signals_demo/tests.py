from django.test import TestCase
from .shapes import Rectangle


class RectangleTests(TestCase):
    def test_iteration_order(self):
        self.assertEqual(
            list(Rectangle(10, 5)),
            [{"length": 10}, {"width": 5}],
        )


class SignalTests(TestCase):
    def test_q1_is_synchronous(self):
        data = self.client.get("/q1/").json()
        self.assertGreaterEqual(data["elapsed_seconds"], 3)
        self.assertEqual(data["log"][-1], "caller: after send")

    def test_q2_same_thread(self):
        self.assertTrue(self.client.get("/q2/").json()["same_thread"])
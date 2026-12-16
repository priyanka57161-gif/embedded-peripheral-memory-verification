import unittest
import subprocess
import os

class TimerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/timer_simulator.c", "-o", "timer_simulator"],
            check=True
        )

    def test_timer_simulation(self):
        result = subprocess.run(
            ["./timer_simulator"],
            capture_output=True,
            text=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Timer Simulation Started", result.stdout)
        self.assertIn("Timer Simulation Finished", result.stdout)

    def test_timer_count(self):
        result = subprocess.run(
            ["./timer_simulator"],
            capture_output=True,
            text=True
        )
        self.assertIn("Timer Count: 1", result.stdout)
        self.assertIn("Timer Count: 5", result.stdout)
        self.assertIn("Timer Completed", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("timer_simulator"):
            os.remove("timer_simulator")

if __name__ == "__main__":
    unittest.main()

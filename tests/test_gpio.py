import unittest
import subprocess
import os

class GPIOTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/gpio_simulator.c", "-o", "gpio_simulator"],
            check=True
        )

    def test_gpio_simulation(self):
        result = subprocess.run(
            ["./gpio_simulator"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("GPIO Simulation Started", result.stdout)
        self.assertIn("GPIO Simulation Completed", result.stdout)

    def test_gpio_pin_values(self):
        result = subprocess.run(
            ["./gpio_simulator"],
            capture_output=True,
            text=True
        )

        self.assertIn("GPIO Pin 0 Read: 1", result.stdout)
        self.assertIn("GPIO Pin 3 Read: 0", result.stdout)
        self.assertIn("GPIO Pin 7 Read: 1", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("gpio_simulator"):
            os.remove("gpio_simulator")


if __name__ == "__main__":
    unittest.main()
  

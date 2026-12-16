import unittest
import subprocess
import os

class UARTTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/uart_simulator.c", "-o", "uart_simulator"],
            check=True
        )

    def test_uart_simulation(self):
        result = subprocess.run(
            ["./uart_simulator"],
            capture_output=True,
            text=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("UART Simulation Started", result.stdout)
        self.assertIn("UART Simulation Completed", result.stdout)

    def test_uart_data_transfer(self):
        result = subprocess.run(
            ["./uart_simulator"],
            capture_output=True,
            text=True
        )
        self.assertIn("UART Sent: Hello Embedded System", result.stdout)
        self.assertIn("UART Received: Hello Embedded System", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("uart_simulator"):
            os.remove("uart_simulator")

if __name__ == "__main__":
    unittest.main()

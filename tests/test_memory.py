import unittest
import subprocess
import os

class MemoryVerificationTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["gcc", "src/memory_verification.c", "-o", "memory_verification"],
            check=True
        )

    def test_memory_verification(self):
        result = subprocess.run(
            ["./memory_verification"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "Memory Verification Started",
            result.stdout
        )
        self.assertIn(
            "Memory Verification Completed",
            result.stdout
        )

    def test_memory_values(self):
        result = subprocess.run(
            ["./memory_verification"],
            capture_output=True,
            text=True
        )

        self.assertIn("Memory[0] = 100", result.stdout)
        self.assertIn("Memory[5] = 500", result.stdout)
        self.assertIn("Memory[15] = 1500", result.stdout)

    @classmethod
    def tearDownClass(cls):
        if os.path.exists("memory_verification"):
            os.remove("memory_verification")


if __name__ == "__main__":
    unittest.main()
  

import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual(run('cpu')['selected_backend'], 'cpu-small')
        self.assertEqual(run('gpu')['selected_backend'], 'gpu-large')
        self.assertFalse(run('gpu')['actual_inference_executed'])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()

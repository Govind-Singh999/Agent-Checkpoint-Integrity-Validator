import unittest
from main import run

class Tests(unittest.TestCase):
    def test_case_00(self):
        self.assertEqual(run([{'seq': 1, 'previous': '0000000000000000000000000000000000000000000000000000000000000000', 'payload': {'state': 'ready'}, 'digest': '32c78b73ff565858f8d3fef1dfed2365b7a0364902b71ffcc97912adbea2a497'}]), {'records': 1, 'valid': True, 'findings': []})
    def test_case_01(self):
        self.assertEqual(run([]), {'records': 0, 'valid': True, 'findings': []})
    def test_case_02(self):
        self.assertEqual(run([{'seq': 1, 'previous': '0000000000000000000000000000000000000000000000000000000000000000', 'payload': {'state': 'changed'}, 'digest': '32c78b73ff565858f8d3fef1dfed2365b7a0364902b71ffcc97912adbea2a497'}]), {'records': 1, 'valid': False, 'findings': [[1, 'digest']]})
    def test_case_03(self):
        self.assertEqual(run([{'seq': 2, 'previous': '0000000000000000000000000000000000000000000000000000000000000000', 'payload': {'state': 'ready'}, 'digest': '32c78b73ff565858f8d3fef1dfed2365b7a0364902b71ffcc97912adbea2a497'}]), {'records': 1, 'valid': False, 'findings': [[1, 'sequence'], [1, 'digest']]})
    def test_invalid_00(self):
        with self.assertRaises(ValueError):
            run({})
    def test_invalid_01(self):
        with self.assertRaises(ValueError):
            run([{}])
    def test_invalid_02(self):
        with self.assertRaises(ValueError):
            run([{'seq': 1, 'previous': '0000000000000000000000000000000000000000000000000000000000000000', 'payload': {}, 'digest': None}])

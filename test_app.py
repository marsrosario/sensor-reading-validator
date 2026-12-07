from app import validate
import unittest
class TestApp(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate([{"sensor":"a","value":"23.5"}])[0]["numeric"],23.5)
    def test_invalid(self):
        for r in [{"sensor":"a","value":"NaN"},{"sensor":"a","value":"140"},{"value":"18"},{"sensor":"a","value":"not available"}]:
            self.assertEqual(validate([r])[0]["status"],"rejected")
    def test_boundaries(self):
        self.assertTrue(all(r["status"]=="valid" for r in validate([{"sensor":"a","value":x} for x in [-50,100]])))

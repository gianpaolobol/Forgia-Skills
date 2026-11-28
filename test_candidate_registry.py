import unittest
from candidate_registry import assess

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.c = {"source":"https://github.com/example/skill","revision":"a"*40}
    def test_quarantine(self):
        self.assertEqual(assess(self.c)["status"], "quarantine")
    def test_unknown_license(self):
        self.assertIn("license_review", assess(self.c)["flags"])
    def test_unpinned(self):
        with self.assertRaises(ValueError):
            assess(dict(self.c, revision="main"))
    def test_local_source(self):
        with self.assertRaises(ValueError):
            assess(dict(self.c, source="file:///tmp/skill"))
    def test_permissions(self):
        self.assertIn("permission_review", assess(dict(self.c, permissions=["network"]))["flags"])

if __name__ == "__main__":
    unittest.main()

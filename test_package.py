import unittest
from seo_diagnostics import origin, check
class PackageTests(unittest.TestCase):
    def test_default_port(self):
        self.assertEqual(origin("https://example.com"), ("https","example.com",443))

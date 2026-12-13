import unittest

from slugify import slugify


class SlugifyTest(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(slugify("Kubernetes"), "kubernetes")

    def test_punctuation_collapses(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_accents(self):
        self.assertEqual(slugify("Crème Brûlée"), "creme-brulee")

    def test_edges_trimmed(self):
        self.assertEqual(slugify("  --AX on Kind--  "), "ax-on-kind")


if __name__ == "__main__":
    unittest.main()

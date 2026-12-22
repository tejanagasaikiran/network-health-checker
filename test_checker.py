import unittest
from checker import resolve
class TestChecker(unittest.TestCase):
    def test_localhost_resolves(self): self.assertIsNotNone(resolve("localhost"))
if __name__=="__main__": unittest.main()

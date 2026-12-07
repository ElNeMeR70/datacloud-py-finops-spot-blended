import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.blended_hourly(2, 0.2, 5, 0.06), 0.7)
if __name__=='__main__': unittest.main()

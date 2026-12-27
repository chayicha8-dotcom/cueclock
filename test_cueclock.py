import unittest
from cueclock import marks, starts

class Tests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([marks(t)['nearest'] for t in (0,499,500,999,1000)], [0,0,1,1,1])
        self.assertEqual(marks(1000),dict(floor=1,nearest=1,ceiling=1))

    def test_timestamp(self):
        self.assertEqual(list(starts("1\n01:00:03,120 --> 01:00:04,200\nText")), [3603120])

    def test_all_offsets(self):
        for t in range(1000):
            m = marks(t)
            self.assertLessEqual(1000*m['floor'], t)
            self.assertGreaterEqual(1000*m['ceiling'], t)
            self.assertLessEqual(abs(1000*m['nearest']-t), 500)

if __name__ == '__main__':
    unittest.main()

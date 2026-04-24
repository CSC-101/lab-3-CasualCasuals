import unittest
import functions

class Lab3TestCases(unittest.TestCase):
    def test_double_one(self):
        result = functions.double(2)
        expected = 4
        self.assertEqual(expected, result)

    def test_double_two(self):
        result = functions.double(3)
        expected = 6
        self.assertEqual(expected, result)


if __name__ == '__main__':
    unittest.main()

    # If test_double_one had been the only testing function, the tests would have passed the first time.
    # Would that have meant that the code was correct?
# No because it was faulty but missed the bug
    # While waiting to demonstrate completion of the lab, ponder how many tests one might need to sufficiently test this function.
# You just need to test a number that isn't two because n^2 = n * 2 which means it wasn't a syntax error but a logic error
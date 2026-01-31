import unittest
import operations
import math
# this is making sure unittest is working properly

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(operations.add(1,3), 4, "1+3 != 4")
        self.assertNotEqual(operations.add(9,10), 21, "9+10 = 21?!")
        self.assertEqual(operations.add(1.5,3.5), 5, "issue with floats")
        with self.assertRaises(TypeError):
            operations.subtract("beans", "toast")

    def test_subtraction(self):
        self.assertEqual(operations.subtract(3,1), 2, "3-1 != 2")
        self.assertEqual(operations.subtract(1,10), -9, "1-10 != -9")
        self.assertEqual(operations.subtract(1.5,3.5), -2, "issue with floats")
        with self.assertRaises(TypeError):
            operations.subtract("beans", "toast")

    def test_multiplication(self):
        self.assertEqual(operations.multiply(3,2), 6, "3 * 2 != 6")
        self.assertEqual(operations.multiply(-3,-9), 27, "-3*-9 != 27")
        self.assertEqual(operations.multiply(-3,8), -24, "-3*8 != -24")
        self.assertEqual(operations.multiply(1.5,3.5), 5.25, "issue with floats")
        with self.assertRaises(TypeError):
            operations.subtract("beans", "toast")

    def test_division(self):
        self.assertEqual(operations.divide(6,2), 3, "6/2 != 3")
        self.assertEqual(operations.divide(1,2), 0.5, "1/2 != 2")
        with self.assertRaises(ZeroDivisionError):
            operations.divide(1, 0)
        with self.assertRaises(TypeError):
            operations.subtract("beans", "toast")
    
    def test_squareRoot(self):

        for x in range(100):
            self.assertEqual(operations.sqrt(x**2), x)
        with self.assertRaises(TypeError):
            operations.subtract("beans", "toast")
        with self.assertRaises(ZeroDivisionError):
            operations.divide(0)
        
if __name__ == '__operations__':
    unittest.operations()
    
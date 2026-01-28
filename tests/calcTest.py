import unittest
import main
import math
# this is making sure unittest is working properly

class TestCalculator(unittest.TestCase):

    def test_addition1(self):
        self.assertEqual(main.add(1,3), 4, "1+3 != 4")
        self.assertNotEqual(main.add(9,10), 21, "9+10 = 21?!")
        self.assertEqual(main.add(1.5,3.5), 5, "issue with floats")
        with self.assertRaises(TypeError):
            main.subtract("beans", "toast")

    def test_subtraction(self):
        self.assertEqual(main.subtract(3,1), 2, "3-1 != 2")
        self.assertEqual(main.subtract(1,10), -9, "1-10 != -9")
        self.assertEqual(main.subtract(1.5,3.5), -2, "issue with floats")
        with self.assertRaises(TypeError):
            main.subtract("beans", "toast")

    def test_multiplication(self):
        self.assertEqual(main.multiply(3,2), 6, "3 * 2 != 6")
        self.assertEqual(main.multiply(-3,-9), 27, "-3*-9 != 27")
        self.assertEqual(main.multiply(-3,8), -24, "-3*8 != -24")
        self.assertEqual(main.multiply(1.5,3.5), 5.25, "issue with floats")
        with self.assertRaises(TypeError):
            main.subtract("beans", "toast")

    def test_division(self):
        self.assertEqual(main.divide(6,2), 3, "6/2 != 3")
        self.assertEqual(main.divide(1,2), 0.5, "1/2 != 2")
        with self.assertRaises(TypeError):
            main.subtract("beans", "toast")
    
    def test_squareRoot(self):
        for x in range(100):
            self.assertEqual(main.sqrt(x**2), x)
        with self.assertRaises(TypeError):
            main.subtract("beans", "toast")
        
        
if __name__ == '__main__':
    unittest.main()
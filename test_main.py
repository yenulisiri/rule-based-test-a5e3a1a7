import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.assertEqual(self.calculator.add(5, 3), 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(5, 3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(5, 3), 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(15, 3), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")
    
    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.performCalculation = MagicMock()
        self.ui.start()
        self.ui.performCalculation.assert_called()

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")
    
    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        mock_print.assert_called_with("Calculator cleared!")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', '5', '3'])
    def test_getNumberInput_valid_input(self, mock_input):
        self.assertEqual(self.ui.getNumberInput("Enter a number: "), 5.0)
    
    @patch('builtins.input', side_effect=['abc', '5'])
    @patch('builtins.print')
    def test_getNumberInput_invalid_then_valid_input(self, mock_print, mock_input):
        self.assertEqual(self.ui.getNumberInput("Enter a number: "), 5.0)
        mock_print.assert_called_with("Please enter a valid number!")

    @patch('builtins.input', side_effect=['1', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_addition(self, mock_print, mock_input):
        self.ui.calculator.add = MagicMock(return_value=8)
        self.ui.performCalculation('1')
        self.ui.calculator.add.assert_called_with(5.0, 3.0)
        mock_print.assert_called_with("5.0 + 3.0 = 8")

    @patch('builtins.input', side_effect=['2', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_subtraction(self, mock_print, mock_input):
        self.ui.calculator.subtract = MagicMock(return_value=2)
        self.ui.performCalculation('2')
        self.ui.calculator.subtract.assert_called_with(5.0, 3.0)
        mock_print.assert_called_with("5.0 - 3.0 = 2")

    @patch('builtins.input', side_effect=['3', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_multiplication(self, mock_print, mock_input):
        self.ui.calculator.multiply = MagicMock(return_value=15)
        self.ui.performCalculation('3')
        self.ui.calculator.multiply.assert_called_with(5.0, 3.0)
        mock_print.assert_called_with("5.0 * 3.0 = 15")

    @patch('builtins.input', side_effect=['4', '6', '3'])
    @patch('builtins.print')
    def test_performCalculation_division(self, mock_print, mock_input):
        self.ui.calculator.divide = MagicMock(return_value=2)
        self.ui.performCalculation('4')
        self.ui.calculator.divide.assert_called_with(6.0, 3.0)
        mock_print.assert_called_with("6.0 / 3.0 = 2")

    @patch('builtins.input', side_effect=['4', '6', '0'])
    @patch('builtins.print')
    def test_performCalculation_division_by_zero(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        mock_print.assert_called_with("Error: Cannot divide by zero")

if __name__ == '__main__':
    unittest.main()
"""Unit tests for programmer calculator."""

import unittest
from calculator import (
    parse_number, add, sub, bitwise_and, bitwise_or, 
    bitwise_xor, bitwise_not, shift_left, shift_right, format_result
)


class TestParseNumber(unittest.TestCase):
    """Test number parsing from different formats."""
    
    def test_parse_decimal(self):
        self.assertEqual(parse_number("42"), 42)
        self.assertEqual(parse_number("0"), 0)
        self.assertEqual(parse_number("255"), 255)
    
    def test_parse_hexadecimal(self):
        self.assertEqual(parse_number("0xFF"), 255)
        self.assertEqual(parse_number("0x10"), 16)
        self.assertEqual(parse_number("0x0"), 0)
        self.assertEqual(parse_number("0xDEADBEEF"), 3735928559)
    
    def test_parse_binary(self):
        self.assertEqual(parse_number("0b1010"), 10)
        self.assertEqual(parse_number("0b11111111"), 255)
        self.assertEqual(parse_number("0b0"), 0)
    
    def test_parse_octal(self):
        self.assertEqual(parse_number("0o77"), 63)
        self.assertEqual(parse_number("0o10"), 8)
        self.assertEqual(parse_number("0o377"), 255)
    
    def test_parse_integer_input(self):
        self.assertEqual(parse_number(42), 42)
        self.assertEqual(parse_number(0), 0)
    
    def test_parse_invalid(self):
        with self.assertRaises(ValueError):
            parse_number("invalid")
        with self.assertRaises(ValueError):
            parse_number("0xGG")


class TestArithmeticOperations(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(100, 200), 300)
    
    def test_add_hex(self):
        self.assertEqual(add("0x10", "0x20"), 48)
        self.assertEqual(add("0xFF", 1), 256)
    
    def test_add_binary(self):
        self.assertEqual(add("0b1010", "0b0101"), 15)
    
    def test_add_mixed_formats(self):
        self.assertEqual(add("0x10", 10), 26)
        self.assertEqual(add("0b1010", "0o12"), 20)
    
    def test_sub_decimal(self):
        self.assertEqual(sub(10, 3), 7)
        self.assertEqual(sub(100, 50), 50)
    
    def test_sub_hex(self):
        self.assertEqual(sub("0x20", "0x10"), 16)
        self.assertEqual(sub("0xFF", "0x0F"), 240)
    
    def test_sub_negative_result(self):
        self.assertEqual(sub(5, 10), -5)


class TestBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and_basic(self):
        self.assertEqual(bitwise_and(0b1100, 0b1010), 0b1000)
        self.assertEqual(bitwise_and(0xFF, 0x0F), 0x0F)
    
    def test_and_hex_input(self):
        self.assertEqual(bitwise_and("0xFF", "0xF0"), 0xF0)
    
    def test_or_basic(self):
        self.assertEqual(bitwise_or(0b1100, 0b1010), 0b1110)
        self.assertEqual(bitwise_or(0xF0, 0x0F), 0xFF)
    
    def test_or_hex_input(self):
        self.assertEqual(bitwise_or("0x0F", "0xF0"), 0xFF)
    
    def test_xor_basic(self):
        self.assertEqual(bitwise_xor(0b1100, 0b1010), 0b0110)
        self.assertEqual(bitwise_xor(0xFF, 0xFF), 0)
    
    def test_xor_hex_input(self):
        self.assertEqual(bitwise_xor("0xAA", "0x55"), 0xFF)
    
    def test_not_basic(self):
        # Python's ~ returns -(n+1)
        self.assertEqual(bitwise_not(0), -1)
        self.assertEqual(bitwise_not(1), -2)
        self.assertEqual(bitwise_not(-1), 0)
    
    def test_not_hex_input(self):
        self.assertEqual(bitwise_not("0x00"), -1)
        self.assertEqual(bitwise_not("0xFF"), -256)


class TestShiftOperations(unittest.TestCase):
    """Test shift operations."""
    
    def test_shift_left_basic(self):
        self.assertEqual(shift_left(1, 1), 2)
        self.assertEqual(shift_left(1, 4), 16)
        self.assertEqual(shift_left(0b1010, 2), 0b101000)
    
    def test_shift_left_hex_input(self):
        self.assertEqual(shift_left("0x1", 4), 16)
        self.assertEqual(shift_left("0xFF", 8), 0xFF00)
    
    def test_shift_right_basic(self):
        self.assertEqual(shift_right(16, 1), 8)
        self.assertEqual(shift_right(16, 4), 1)
        self.assertEqual(shift_right(0b101000, 2), 0b1010)
    
    def test_shift_right_hex_input(self):
        self.assertEqual(shift_right("0xFF00", 8), 0xFF)
        self.assertEqual(shift_right("0x10", 4), 1)
    
    def test_shift_zero(self):
        self.assertEqual(shift_left(42, 0), 42)
        self.assertEqual(shift_right(42, 0), 42)


class TestFormatResult(unittest.TestCase):
    """Test result formatting."""
    
    def test_format_decimal(self):
        self.assertEqual(format_result(42, 'dec'), '42')
        self.assertEqual(format_result(255, 'dec'), '255')
    
    def test_format_hexadecimal(self):
        self.assertEqual(format_result(255, 'hex'), '0xff')
        self.assertEqual(format_result(16, 'hex'), '0x10')
    
    def test_format_binary(self):
        self.assertEqual(format_result(10, 'bin'), '0b1010')
        self.assertEqual(format_result(255, 'bin'), '0b11111111')
    
    def test_format_octal(self):
        self.assertEqual(format_result(8, 'oct'), '0o10')
        self.assertEqual(format_result(63, 'oct'), '0o77')


if __name__ == '__main__':
    unittest.main()

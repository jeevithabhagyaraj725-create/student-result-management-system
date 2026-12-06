import unittest

from student_result import (
    validate_marks,
    calculate_average,
    calculate_grade,
    get_result
)


class TestStudentResult(unittest.TestCase):

    def test_valid_marks(self):
        self.assertTrue(validate_marks([80, 90, 70]))

    def test_calculate_average(self):
        self.assertEqual(calculate_average([80, 90, 70]), 80)

    def test_grade_A(self):
        self.assertEqual(calculate_grade(95), "A")

    def test_grade_B(self):
        self.assertEqual(calculate_grade(80), "B")

    def test_grade_C(self):
        self.assertEqual(calculate_grade(65), "C")

    def test_grade_D(self):
        self.assertEqual(calculate_grade(45), "D")

    def test_grade_F(self):
        self.assertEqual(calculate_grade(30), "F")

    def test_pass_result(self):
        result = get_result([80, 90, 70])
        self.assertEqual(result["status"], "Pass")

    def test_fail_result(self):
        result = get_result([20, 30, 25])
        self.assertEqual(result["status"], "Fail")

    def test_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([120, 80])

    def test_negative_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([-10, 50])


if __name__ == "__main__":
    unittest.main()
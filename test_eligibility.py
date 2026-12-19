
import pytest

from eligibility import check_eligibility


def test_student_with_high_gpa_is_eligible():
    result = check_eligibility(3.5)

    assert result == "Eligible for course registration."


def test_student_with_minimum_gpa_is_eligible():
    result = check_eligibility(2.0)

    assert result == "Eligible for course registration."


def test_student_with_low_gpa_is_not_eligible():
    result = check_eligibility(1.5)

    assert result == "Not eligible for course registration."


def test_student_with_zero_gpa_is_not_eligible():
    result = check_eligibility(0.0)

    assert result == "Not eligible for course registration."


def test_student_with_maximum_gpa_is_eligible():
    result = check_eligibility(4.0)

    assert result == "Eligible for course registration."


def test_gpa_below_valid_range():
    with pytest.raises(ValueError):
        check_eligibility(-0.5)


def test_gpa_above_valid_range():
    with pytest.raises(ValueError):
        check_eligibility(4.5)


def test_gpa_with_invalid_data_type():
    with pytest.raises(ValueError):
        check_eligibility("excellent")


def test_boolean_gpa_is_rejected():
    with pytest.raises(ValueError):
        check_eligibility(True)

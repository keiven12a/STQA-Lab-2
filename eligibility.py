
def check_eligibility(gpa):
    """
    Check whether a student is eligible to register for a course.

    GPA must be between 0.0 and 4.0.
    A minimum GPA of 2.0 is required.
    """

    # Validate GPA
    if not isinstance(gpa, (int, float)) or isinstance(gpa, bool):
        raise ValueError("GPA must be a number.")

    if not 0.0 <= gpa <= 4.0:
        raise ValueError("GPA must be between 0.0 and 4.0.")

    # Check eligibility
    if gpa >= 2.0:
        return "Eligible for course registration."

    return "Not eligible for course registration."

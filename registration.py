
def register_course(student_id, course_id, registrations):
    """
    Register a student for a course.

    Parameters:
        student_id: The student's ID.
        course_id: The course ID.
        registrations: A set containing existing registrations.

    Returns:
        A message describing the registration result.
    """

    # Check whether student ID is empty
    if not isinstance(student_id, str) or not student_id.strip():
        return "Registration failed: Student ID is required."

    # Check whether course ID is empty
    if not isinstance(course_id, str) or not course_id.strip():
        return "Registration failed: Course ID is required."

    # Create a unique registration record
    registration = (student_id, course_id)

    # Check for duplicate registration
    if registration in registrations:
        return "Registration failed: Student is already registered for this course."

    # Save the registration
    registrations.add(registration)

    return "Registration successful!"

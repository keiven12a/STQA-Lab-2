
from registration import register_course


def test_successful_registration():
    registrations = set()

    result = register_course("ST001", "CS101", registrations)

    assert result == "Registration successful!"
    assert ("ST001", "CS101") in registrations


def test_empty_student_id():
    registrations = set()

    result = register_course("", "CS101", registrations)

    assert result == "Registration failed: Student ID is required."


def test_empty_course_id():
    registrations = set()

    result = register_course("ST001", "", registrations)

    assert result == "Registration failed: Course ID is required."


def test_duplicate_registration():
    registrations = {("ST001", "CS101")}

    result = register_course("ST001", "CS101", registrations)

    assert result == "Registration failed: Student is already registered for this course."

   

def test_student_id_with_only_spaces():
    registrations = set()

    result = register_course("   ", "CS101", registrations)

    assert result == "Registration failed: Student ID is required."


def test_course_id_with_only_spaces():
    registrations = set()

    result = register_course("ST001", "   ", registrations)

    assert result == "Registration failed: Course ID is required."


def test_same_student_can_register_for_different_courses():
    registrations = {("ST001", "CS101")}

    result = register_course("ST001", "CS102", registrations)

    assert result == "Registration successful!"
    assert ("ST001", "CS102") in registrations

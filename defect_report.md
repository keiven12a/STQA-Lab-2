
# Software Defect Report – STQA Lab 2

## 1. Defect Title

Duplicate Course Registration

## 2. Defect ID

BUG-001

## 3. Description

The registration system should prevent a student from registering for the same course more than once.

If duplicate registration is allowed, the system may store repeated registration records and produce incorrect registration information.

## 4. Steps to Reproduce

1. Create an empty registration set.
2. Register student ST001 for course CS101.
3. Attempt to register student ST001 for course CS101 again.
4. Observe the system response.

## 5. Expected Result

The system should reject the second registration and display:

"Registration failed: Student is already registered for this course."

## 6. Actual Result

The system rejects the duplicate registration and displays the expected error message.

## 7. Severity

Medium

## 8. Status

Not Reproducible in the Current Implementation.

## 9. Detection Method

Automated testing using pytest.

## 10. Conclusion

The duplicate registration test passed. The current implementation correctly prevents duplicate registrations.

The defect described above is a hypothetical example used to demonstrate defect reporting. It is not an actual defect found in the current implementation.

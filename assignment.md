
# Individual Assignment – STQA Lab 2

## 1. Introduction

Software testing is an important activity in Software Quality Assurance. It helps developers identify defects and verify that software meets its requirements.

In this assignment, I applied software testing techniques using Python and pytest.

## 2. Objectives

- Understand automated software testing.
- Develop test cases for different input conditions.
- Apply positive and negative testing.
- Perform boundary-value testing.
- Identify and document software defects.

## 3. Implementation

I implemented two Python functions:

### Course Registration

The registration function checks student IDs and course IDs, prevents empty inputs, and rejects duplicate registrations.

### Student Eligibility

The eligibility function checks a student's GPA and determines whether the student meets the minimum GPA requirement.

For this implementation, the valid GPA range is 0.0 to 4.0, and the minimum eligible GPA is 2.0.

## 4. Testing Approach

I used the following testing techniques:

- Positive testing: Testing valid inputs.
- Negative testing: Testing invalid inputs.
- Boundary-value testing: Testing values at the limits.
- Exception testing: Checking whether invalid values raise the expected exceptions.

## 5. Test Results

| Module | Tests Executed | Passed |
|---|---:|---:|
| Registration | 7 | 7 |
| Eligibility | 9 | 9 |
| Total | 16 | 16 |

All 16 automated tests passed successfully.

## 6. Conclusion

Through this assignment, I gained practical experience in writing Python programs and testing them with pytest.

I learned how automated testing improves software quality by checking expected behavior, detecting errors, and verifying input validation.
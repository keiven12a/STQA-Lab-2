
# Test Cases – Course Registration System

## 1. Purpose

The purpose of these test cases is to verify that the course registration system works correctly for valid and invalid inputs.

## 2. Test Scenarios

| Test ID | Test Scenario | Input | Expected Result |
|---|---|---|---|
| TC01 | Register with valid student information | Valid student ID and course ID | Registration successful |
| TC02 | Register with empty student ID | Empty student ID | Registration rejected |
| TC03 | Register with empty course ID | Empty course ID | Registration rejected |
| TC04 | Register with invalid student ID | Invalid student ID | Registration rejected |
| TC05 | Register with invalid course ID | Invalid course ID | Registration rejected |
| TC06 | Register an already registered student | Duplicate registration | Registration rejected |
| TC07 | Register with missing information | Missing required information | Registration rejected |

## 3. Testing Techniques

### Positive Testing

Checks whether the system accepts valid student and course information.

### Negative Testing

Checks whether the system rejects invalid or missing information.

### Boundary Value Testing

Checks values at the limits of the allowed input conditions.

### Exception Testing

Checks whether the system handles unexpected or invalid inputs correctly.

## 4. Expected Outcome

The registration system should accept valid registration requests and reject invalid requests with appropriate error messages.

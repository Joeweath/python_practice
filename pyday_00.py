services = [
    {"name": "booking", "expected": "1.4.0", "actual": "1.4.0"},
    {"name": "payments", "expected": "2.1.0", "actual": "2.0.0"},
    {"name": "notifications", "expected": "3.0.0", "actual": ""},
]

# Variables, strings, and conditionals
# 1. Format a release message. Create variables for a service named booking, an expected version of 1.4.0, and an actual version of 1.3.9. Use one f-string to print booking | expected 1.4.0 | actual 1.3.9.
# 2. Predict the output before running it. What does this print, and why? What would you change so is_match is True?
#    expected = "1.4.0"actual = "1.4.0 "is_match = expected == actualprint(is_match)
# 3. Check for a version match. Ask the user for the expected and actual versions. Print PASS if they match and FAIL if they differ. Run your script once for each outcome.
# exp_version = input("What is the expected version? ")
# act_version = input("What is the actual version? ")
# if str(exp_version) == str(act_version):
#     print("PASS")
# else: print("FAIL") 
# 4. Handle blank input. Update Question 3 so it prints ERROR if either version is blank or contains only spaces. What happens if both versions are blank? Make sure the result is ERROR.
# Lists, dictionaries, and loops
# Use this same sample data for Questions 5–10.
# services = [    {"name": "booking", "expected": "1.4.0", "actual": "1.4.0"},    {"name": "payments", "expected": "2.1.0", "actual": "2.0.0"},    {"name": "notifications", "expected": "3.0.0", "actual": ""},]

# if len(exp_version) < 1 or len(act_version) < 1:
#     print("ERROR")
# 5. Read from a list of dictionaries. Print the name and actual version of payments by accessing its record in services.
# 6. Loop through the services. Print the name and expected version of every service in services. Add a fourth service and confirm your loop picks it up without any changes.
services.append({"name": "equipment", "expected": "1.2.0", "actual": "1.2.0"})

for service in services:
    print(service["name"], service["expected"])
# 7. Bring the pieces together. Inside your loop, apply the rules from Question 4. Print one line per service in the format booking: PASS.
# 8. Count the results. Add counters for passes, failures, and errors. After the loop, print one summary line. Change the payments actual version to match and verify that the summary updates.
# Functions
# 9. Return a status. Write check_version(expected, actual) so it returns "PASS", "FAIL", or "ERROR". Call it three times, once for each outcome, and print the returned value outside the function.
# 10. Use the function in your checker. Update Question 8 so the loop calls check_version() for each service. Keep the result lines and summary working. T
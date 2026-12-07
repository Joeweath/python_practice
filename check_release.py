services = [
    {"name": "booking", "expected": "1.4.0", "actual": "1.4.0"},
    {"name": "payments", "expected": "2.1.0", "actual": "2.0.0"},
    {"name": "notifications", "expected": "3.0.0", "actual": ""},
]

services.append({"name": "equipment", "expected": "1.2.0", "actual": "1.2.0"})

for service in services:
    expected = service["expected"].strip()
    actual = service["actual"].strip()

    if expected == "" or actual == "":
        status = "ERROR"
    elif expected == actual:
        status = "PASS"
    else:
        status = "FAIL"

    print(f"{service['name']}: {status}")
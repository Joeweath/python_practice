from pathlib import Path
import json
def main():

    try:    
        with open("samples/release.json", "r") as file:
            version = file.read()
            parse_version = json.loads(version)
            print(version, f"version is {parse_version["version"]}")
    except TypeError:
        print("JSON loads expect a string")
    except FileNotFoundError:
        print("File not found")
    except json.JSONDecodeError:
        print("Invalid JSON format or syntax errors")
#     release = Path.cwd()/ "release.json"
#     with open(release, "r" ) as r:
#         try:
#             r.read()
#         except FileNotFoundError:
#             print(f"{r.name} not Found")
# services = [
#     {"name": "booking", "expected": "1.4.0", "actual": "1.4.0"},
#     {"name": "payments", "expected": "2.1.0", "actual": "2.0.0"},
#     {"name": "notifications", "expected": "3.0.0", "actual": ""},
# ]

# services.append({"name": "equipment", "expected": "1.2.0", "actual": "1.2.0"})

# for service in services:
#     expected = service["expected"].strip()
#     actual = service["actual"].strip()

#     if expected == "" or actual == "":
#         status = "ERROR"
#     elif expected == actual:
#         status = "PASS"
#     else:
#         status = "FAIL"






main()
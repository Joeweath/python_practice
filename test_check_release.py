from pathlib import Path
import json
def test_main():
    try:
        release_path = Path(__file__).resolve().parent/"samples"/ "release.json"
        with open(release_path, "r", encoding="utf-8") as file:
            r_file = file.read()
            if len(r_file.strip()) == 0:
                print("empty dictonary")
                return 

            print(r_file)
            p_file = json.loads(r_file)
            # print(type(p_file))
            if not isinstance(p_file, dict):
                print("JSON must be a dictionary")
                return
            if  not isinstance(p_file["version"], str) : 
                print("Version must be a string")
                return
            if "version" not in p_file:
                print("version key not found")
                return
            print(f"Version: {p_file["version"]}")
    except FileNotFoundError:
        print("file not found")
    except json.JSONDecodeError:
        print("invalid json format or syntax error")

    assert isinstance(p_file, object)
    assert isinstance(r_file, str)


test_main()
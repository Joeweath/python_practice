from pathlib import Path
import json


def feed_path(filename):
    script_path = Path(__file__).resolve()
    return script_path.parent / "data" / filename
    


def count_jobs(path):
    with open(feed_path(path), 'r',encoding="UTF-8") as f:
        data = json.load(f)
        return len(data.get("jobs"))


def delivery_status(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            json.load(f)
            return "received"
    except FileNotFoundError:
        return "missing"

def decode_status(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return "decoded"
    except json.JSONDecodeError:
        return "malformed"
    except FileNotFoundError:
        return "missing"

def inspect_feed(path):
    try:     
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, dict) and isinstance(data.get("jobs"), list):
             return ("ok", len(data["jobs"]))
            else:
                return ("schema", None)
    except json.JSONDecodeError:
            return ("malformed", None)
    except FileNotFoundError:
            return ("missing", None)


print(inspect_feed(feed_path("jobs.json")))
print(inspect_feed(feed_path("empty.json")))
print(inspect_feed(feed_path("wrong.json")))
print(inspect_feed(feed_path("array.json")))
print(inspect_feed(feed_path("no_key.json")))
print(inspect_feed(feed_path("cut.json")))
print(inspect_feed(feed_path("late.json")))
print(inspect_feed(feed_path("jobs.json")))
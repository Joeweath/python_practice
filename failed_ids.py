import json


def failed_ids(payload):
    failed = []
    seen = set()

    try:
        payload_json = json.loads(payload)

        for job in payload_json["jobs"]:
            if job["status"] == "failed" and job["id"] not in seen:
                seen.add(job["id"])
                failed.append(job["id"])

        return failed

    except json.JSONDecodeError:
        raise ValueError("invalid payload")

print(failed_ids(payload))
# ["J7", "J9"]

print(failed_ids('{"jobs":[]}'))
# []

print(failed_ids('{"jobs":[{"id":"B","status":"ok"},{"id":"A","status":"failed"},{"id":"B","status":"failed"}]}'))
# ["A", "B"]

print(failed_ids(payload))
# ["J7", "J9"]

print(failed_ids("{"))
# ValueError: invalid payload
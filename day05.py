test_limits = [0, 3, 5, -1, 6]
test_settings = ["2", "0", "", "off", "6"]
def trace_setting(raw):
    event = []
    try:
        int(raw)
    except ValueError:
        event.append("invalid")
    else:
        event.append("valid")
    finally:
        event.append("finished")
    return event


def validate_limit(limit):
    if limit >= 0 and limit <= 5:
        return limit
    else:
        raise ValueError("retry limit out of range")


# for limit in test_limits:
#     try:
#         validate_limit(limit)
#     except ValueError:
#         print(f"{limit} is outside of range limit")

def  preview_limit(raw):
    try:
        raw_conversion = int(raw)
        if raw_conversion >= 0 and raw_conversion <= 5:
            return raw_conversion
    except ValueError:
        return None
# for test in test_settings:
#     print(preview_limit(test))
test_statuses = ["03", "0", "-1", "bad"]

def setting_status(raw):
    try:
        convert_raw = int(raw)
        if convert_raw < 0 or convert_raw > 5:
            raise ValueError("outside of range")
    except ValueError:
        return "rejected"
    else:
        return f"accepted: {convert_raw}"

# for status in test_statuses:
#     print(setting_status(status))

test_limits = ["2", "bad", "6", "0"]
def audit_limits(values):
    status = {"accepted": 0, "rejected": 0, "checked": 0}
    for limit in values:
        try:
            int(limit)
            if int(limit) < 0 or int(limit) > 5:
                raise ValueError("outside of limit")
        except ValueError:
            status["rejected"] += 1
        else:
            status["accepted"] += 1
        finally:
            status["checked"] += 1
    return status
test_jobs = [
    {"id": "J7", "limit": "0"},
    {"id": "J8"},
    {"id": "J9", "limit": "bad"},
    {"id": "J10", "limit": "7"}
]


def classify_job(job):
    job_id = job["id"]

    try:
        job_limit = int(job["limit"])

        if job_limit < 0 or job_limit > 5:
            raise ValueError("retry limit out of range")

    except KeyError:
        return (job_id, "missing")

    except ValueError:
        return (job_id, "invalid")

    else:
        return (job_id, "ok")


for job in test_jobs:
    print(classify_job(job)) 
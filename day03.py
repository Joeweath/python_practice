jobs = {
    'J7' : {'status' : {
        'state' : 'running',
        'retry_count' : 0
    }},
    'J8' : {'status' : {
        'state' : 'failed',
        'retry_count' : 0
    }},
    }
event = ("J8", "queued")
expected_jobs = ["J7", "J8", "J9", "J7"]
jobs['J8']['status']['retry_count'] += 1
jobs['J8']['status']['retry_count'] += 1

# print(f"J7: {jobs.get('J7').get('status').get('retry_count')}\nJ8: {jobs.get('J8').get('status').get('retry_count')}")

job_id,state = event

jobs[job_id]['status']['state'] = state

# print(f"Jobs ID: {job_id} \nState: {jobs.get(job_id).get('status').get('state')} \nRetry_count: {jobs.get(job_id).get('status').get('retry_count')}")

unique_expected_jobs = set(expected_jobs)
jobs_set = set(jobs.keys())
print(type(unique_expected_jobs), unique_expected_jobs, jobs_set, unique_expected_jobs.difference(jobs_set), len(unique_expected_jobs))
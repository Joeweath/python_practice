job_queue1 = [42, 17, 42, 9, 17]
job_queue2 = [8, 8, 8]
job_queue3 = []

def retry_queue(ids):
    failed_queue = []
    for job in ids:
        if job not in failed_queue:
            failed_queue.append(job)
    return failed_queue

print(retry_queue(job_queue1), retry_queue(job_queue2), retry_queue(job_queue3))
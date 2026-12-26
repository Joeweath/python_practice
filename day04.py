jobs = {
    "J7": ("running", 0),
    "J8": ("failed", 2),
    "J9": ("failed", 3)
}

def remaining_retries(used, limit=3):
    if limit > used:
        retry = limit - used
    else:
        retry = 0
    return retry

def can_retry(state, used, limit=3):
    if state == "failed" and remaining_retries(used, limit):
        return True
    else:
        return False


def retryable_ids(jobs_f, limit=3):
    retryable_jobs = []
    if len(jobs_f) == 0:
        return []
    else:
        for job in jobs_f:
            if can_retry(jobs_f[job][0], jobs_f[job][1], limit):
                retryable_jobs.append(job)
    return retryable_jobs

a = retryable_ids(jobs)
b = retryable_ids({})
c = retryable_ids(jobs)

print(a, b, c, c.append("TEST"))
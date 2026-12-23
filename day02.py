jobs = ["import", "validate", "publish"]

archive = jobs[1:]
jobs.append("archive")
for job in archive:
    pass
    # print(job)

response_times = [180, 420, 95, 300, 210]

# print(response_times[0], response_times[-1], len(response_times))

# print(response_times[1:4], response_times[-2:])

response_times.append(510)
response_times.extend([120, 999])
response_times.pop()
# print(response_times)
slow_response_times = []
for time in response_times:
    if time >= 300:
        slow_response_times.append(time)
    # print("In loop:", slow_response_times)

# print("outside of loop: ", slow_response_times)

sorted_slow_response_times = sorted(slow_response_times, reverse=True)
print(sorted_slow_response_times[:2], slow_response_times)
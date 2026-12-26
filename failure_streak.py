states = ["fail", "pass", "fail", "fail", "fail"]
def first_alert(states_f, threshold=3):
    consecutive_failures = 0
    for index, state in enumerate(states_f):
        if state == "fail":
               consecutive_failures += 1
               if consecutive_failures == threshold:
                    threshold_index = index
        else:
         consecutive_failures = 0
    if consecutive_failures == threshold:
        return threshold_index
    else: 
        return None



print(first_alert(states))
print(first_alert(states, threshold=2))
print(first_alert(["fail"], threshold=1))
print(first_alert(["fail"]))
print(first_alert([]))
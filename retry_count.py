while True:
    try:
        retry_count = int(input("How many times should we retry a failed check? "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if retry_count >= 0:
        break

    print("Retry count must be zero or greater.")

print(f"Retry count: {retry_count}")
total = int("3") * float("19.95")
number = 8.5
print(f"${number:.2f}")
items = 53
boxes = 12
full = items // boxes
left_over = items % boxes
# print(full, left_over)
def calculate_discount(price, discount):
    while True:
        if price < - 0:
            raise ValueError("Price must be a positive number.")
        if discount < 0 or discount > 100:
            raise ValueError("Discount must be between 0-100%.")
        x = discount / 100
        total  = price - price * x
        return round(total, 2)

def split_seconds(total):
    if total < 0 or not isinstance(total, int):
        raise ValueError("must be a whole number")
    hour =  total // 3600
    min = total % 3600 // 60
    sec = total % 60
    return hour, min, sec

print(split_seconds(3725))
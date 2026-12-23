case_purchase_price = [84.00, 78.00, 90.00, 81.00]
units_per_case = 12
shipping_per_case = 12.00
sell_price_per_unit = 15.00
sell_cost_per_unit = 4.00


def supplier_case_price():
    for index, price in  enumerate(case_purchase_price, start=1):
        total = price + shipping_per_case
        price_per_unit =  total / units_per_case
        print(f"quote {index}: ${total:.2f} \n Landed cost per unit: ${price_per_unit:.2f}")

supplier_case_price()
whole_purchase_cost_case = 84.00 #Wholesale purchase cost per case
units_per_case = 12  #Number of units per case
in_shipping_cost = 12.00 #Inbound shipping cost per case
sell_price_unit = 15  #Selling price per unit
sell_expenses_unit = 4 #Selling expenses per unit

def cost_per_unit():
    total = (whole_purchase_cost_case + in_shipping_cost) / units_per_case 
    return total


def profit_per_unit():
    total =  sell_price_unit - sell_expenses_unit - cost_per_unit()
    return total

def profit_per_case():
    total = profit_per_unit() * units_per_case
    return total

print(f"Landed cost per unit: ${cost_per_unit():.2f}")
print(f"Estimated profit per unit:{profit_per_unit():.2f}")
print(f"Estimated profit per case:{profit_per_case():.2f}")

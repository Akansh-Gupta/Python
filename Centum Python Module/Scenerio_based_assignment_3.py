garment = {
    'men': {
        'trousers': {'price': 50, 'stock': 100, 'oderQty': 0, 'sales': 0},
        'suits': {'price': 200, 'stock': 50, 'orderQty': 0, 'sales': 0},
    },
    'women': {
        'dresses': {'price': 100, 'stock': 80, 'oderQty': 0, 'sales': 0},
        'skirts': {'price': 60, 'stock': 120, 'oderQty': 0, 'sales': 0},
    },
    'children': {
        'kidsWear': {'price': 40, 'stock': 150, 'oderQty': 0, 'sales': 0},
    }
}

def display_garments():
    print("Garments Details:")
    for category, garment_info in garment.items():
        print("\nCategory:", category.capitalize())
        for garment_type, details in garment_info.items():
            print(garment_type.capitalize(), ": Price - $", details['price'], "Stock -", details['stock'], "Sales -", details['sales'])

def process_sales(category, garment_type, quantity):
    if category in garment and garment_type in garment[category]:
        if garment[category][garment_type]['stock'] >= quantity:
            garment[category][garment_type]['stock'] -= quantity
            garment[category][garment_type]['stock'] += quantity
        else:
            print("garment not found!")
            
def update_stock(category, garment_type, quantity):
    if category in garment and garment_type in garment[category]:
        garment[category][garment_type]['stock'] += quantity
        print("Stock updated!", quantity, garment_type, "added")
    else:
        print("Garment not found!")

display_garments()
process_sales('men', 'trouser', 10)
update_stock('women', 'dresses', 20)
display_garments()






















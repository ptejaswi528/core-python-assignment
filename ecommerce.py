def total(cart_items):
    if not cart_items:
        return 0
    total_price=sum(cart_items.values())
    num_items=len(cart_items)
    if num_items>5:
        discount=total_price*0.10
        final_price=total_price-discount 
    else:
        final_price=total_price 

    return final_price

cart_items= {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500}
final_total=total(cart_items)
print(f"Total Price: {final_total}")
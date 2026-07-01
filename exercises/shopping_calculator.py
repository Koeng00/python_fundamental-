print('Enter the prices of three items:')
price1 = float(input('Price of item 1: '))
price2 = float(input('Price of item 2: '))
price3 = float(input('Price of item 3: '))

subtotal = price1 + price2 + price3
tax =  subtotal * 0.08
total_with_tax = subtotal + tax

discount = 0
if subtotal > 50:
    discount = total_with_tax * 0.10
total_after_discount = total_with_tax - discount
print(f""" 
--- Itemized Receipt --
Item 1: ${price1:.2f}
Item 2: ${price2:.2f}
Item 3: ${price3:.2f}
Subtotal: ${subtotal:.2f}
Tax (8%): %{tax:.2f}
discount: ${f"Discount (10%): -${discount:.2f}" if discount > 0 else "Discount: $0.00"}
Total: ${total_with_tax:.2f}
""")

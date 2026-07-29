# 1. Storing Details using Variables
customer_name = "Priya Sharma"
invoice_number = "INV20250520"
invoice_date = "20 May 2025"

product_name = "Wireless Headphones"
product_price = 2499.00
quantity = 2
gst_percentage = 18.0
delivery_charge = 99.0

# 2. Calculating Bill Components
total_price = product_price * quantity
gst_amount = total_price * gst_percentage / 100
final_bill = total_price + gst_amount + delivery_charge

# 3. Displaying the Invoice
print("SHOPSMART ONLINE")
print("Invoice")
print("----------------------------------------")
print("Customer Name :", customer_name)
print("Invoice Number:", invoice_number)
print("Invoice Date  :", invoice_date)
print("----------------------------------------")
print("Product Name  :", product_name)
print("Price (INR)   :", product_price)
print("Quantity      :", quantity)
print("Total (INR)   :", total_price)
print("----------------------------------------")
print("Total Price   :", total_price)
print("GST (18%)     :", gst_amount)
print("Delivery Fee  :", delivery_charge)
print("----------------------------------------")
print("Final Bill    :", final_bill)
print("----------------------------------------")
print("Thank you for shopping with ShopSmart!")
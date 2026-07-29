inr_amount = float(input("Amount in INR: "))
exchange_rate = float(input("Conversion Rate (1 INR to USD): "))

# Convert INR to USD
usd_amount = inr_amount * exchange_rate

# Add 2% processing fee
final_usd = usd_amount + (usd_amount * 0.02)

print("Amount in USD:", usd_amount)
print("Final USD Bill (with 2% fee):", final_usd)
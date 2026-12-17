wallet_brl = float(input("Enter the amount in your wallet (BRL): "))

# Dollar exchange rate in 12-17-2026
wallet_usd = wallet_brl / 5.72

print(f"R${wallet_brl:.2f} in equivalent to US${wallet_usd:.2f}")

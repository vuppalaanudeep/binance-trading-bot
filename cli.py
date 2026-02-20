import argparse
from orders import place_order

parser = argparse.ArgumentParser(description="Binance Trading Bot")

parser.add_argument("--symbol", required=True, help="BTCUSDT")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--qty", required=True, help="Quantity")
parser.add_argument("--price", required=False, help="Price for LIMIT")

args = parser.parse_args()

symbol = args.symbol.upper()
side = args.side.upper()
order_type = args.type.upper()
qty = float(args.qty)
price = args.price

print("\n====== ORDER SUMMARY ======")
print(f"Symbol: {symbol}")
print(f"Side: {side}")
print(f"Type: {order_type}")
print(f"Quantity: {qty}")
print(f"Price: {price}")
print("===========================\n")

response = place_order(symbol, side, order_type, qty, price)

print("\n====== ORDER RESPONSE ======")
print(response)
print("============================")
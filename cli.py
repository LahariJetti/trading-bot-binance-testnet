import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order,
    validate_quantity
)

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", required=True, help="Order quantity")
parser.add_argument("--price", help="Price (required for LIMIT orders)")

args = parser.parse_args()

try:
    side = validate_side(args.side)
    order_type = validate_order(args.type)
    quantity = validate_quantity(args.quantity)

    if order_type == "LIMIT" and args.price is None:
        raise ValueError("Price is required for LIMIT orders.")

    print("\n========== ORDER SUMMARY ==========")
    print(f"Symbol   : {args.symbol.upper()}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if args.price:
        print(f"Price    : {args.price}")

    response = place_order(
        args.symbol,
        side,
        order_type,
        quantity,
        args.price
    )

    print("\n========== ORDER RESPONSE ==========")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Average Price : {response.get('avgPrice')}")

    print("\n✅ Order placed successfully!")

except Exception as e:
    print(f"\n❌ Error: {e}")
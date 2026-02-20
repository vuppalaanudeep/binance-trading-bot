from client import get_client
from logger import logger

client = get_client()

def place_order(symbol, side, order_type, qty, price=None):
    try:
        logger.info(f"Placing order: {symbol} {side} {order_type} {qty} {price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=qty
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=qty,
                price=price,
                timeInForce="GTC"
            )
        else:
            return "Invalid order type"

        logger.info(f"Order success: {order}")
        return order

    except Exception as e:
        logger.error(f"Order failed: {e}")
        return f"Error: {e}"
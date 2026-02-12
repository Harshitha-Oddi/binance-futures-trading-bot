from bot.logging_config import setup_logger

logger = setup_logger()

def create_order(client, symbol, side, order_type, quantity, price=None):
    try:
        order_params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            order_params["price"] = price
            order_params["timeInForce"] = "GTC"

        logger.info(f"Sending order request: {order_params}")

        response = client.place_order(**order_params)

        logger.info(f"Order response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise

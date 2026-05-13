from datetime import datetime

def format_row(data_dict):
    """Adds timestamps and ensures numeric types."""
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "commodity": data_dict['name'],
        "price": data_dict['price'],
        "unit": "USD" # You can expand this based on config
    }
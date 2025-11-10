import requests
import logging
import time
import sys

# Set up logging to file
logging.basicConfig(filename='error_log.txt', level=logging.ERROR,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def get_exchange_rate(source_currency, target_currency):
    """
    Fetches the exchange rate from source to target currency using exchangerate-api.com.
    Retries up to 3 times on failure and logs errors.
    Returns the rate if successful, None otherwise.
    """
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            rates = data['rates']
            if source_currency not in rates or target_currency not in rates:
                logging.error(f"Invalid currency code: {source_currency} or {target_currency}")
                return None
            # Rate from source to USD, then to target
            rate = rates[target_currency] / rates[source_currency]
            return rate
        except requests.RequestException as e:
            logging.error(f"Attempt {attempt + 1} failed: {e}")
            if attempt < 2:
                time.sleep(1)  # Wait 1 second before retry
    return None

def main():
    if len(sys.argv) != 4:
        print("Usage: python currency_converter.py <amount> <source_currency> <target_currency>")
        sys.exit(1)

    try:
        amount = float(sys.argv[1])
    except ValueError:
        print("Invalid amount. Please enter a number.")
        sys.exit(1)

    source_currency = sys.argv[2].upper()
    target_currency = sys.argv[3].upper()

    rate = get_exchange_rate(source_currency, target_currency)
    if rate is None:
        print("Failed to fetch exchange rate. Check error_log.txt for details.")
        sys.exit(1)

    converted_amount = amount * rate
    print(f"{amount} {source_currency} is equal to {converted_amount:.2f} {target_currency}")

if __name__ == "__main__":
    main()

import random
import time

def get_bandwidth_usage(account_id: str) -> dict:
    """
    Simulates retrieving bandwidth usage for a given account ID.

    Args:
        account_id (str): The account ID for which to get bandwidth usage.

    Returns:
        dict: A dictionary containing simulated bandwidth usage information.
              Example: {'account_id': 'acc-xyz', 'usage_mb': 1500, 'limit_mb': 2048}
    """
    print(f"Simulating bandwidth usage retrieval for account: {account_id}...")
    # Simulate typical usage data
    usage = random.randint(500, 2000)
    limit = random.randint(usage + 100, 3000) # Ensure limit is generally higher than usage
    
    # Simulate a small chance of exceeding limit for illustrative purposes
    if random.random() < 0.05:
        usage = limit + random.randint(50, 200)

    return {
        'account_id': account_id,
        'usage_mb': usage,
        'limit_mb': limit,
        'timestamp': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    }

if __name__ == '__main__':
    # Example usage:
    test_account = "acc-12345"
    result = get_bandwidth_usage(test_account)
    print(f"Mock result for {test_account}: {result}")

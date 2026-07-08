def alert_high_error_rate(error_rate: float):
    if error_rate > 0.1:
        print(f"Alert: High error rate {error_rate}")

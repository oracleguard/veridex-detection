import schedule

def schedule_retraining():
    schedule.every().day.at("02:00").do(run_retrain)

def run_retrain():
    print("Running model retrain...")

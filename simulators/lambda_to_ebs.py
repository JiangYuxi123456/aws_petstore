import boto3
import json
from datetime import datetime
import random
import uuid

# Initialize the EventBridge client
session = boto3.Session(profile_name='pos_sqs_simulator', region_name='us-east-2')
ebs = session.client('events')

# Your specific event data
def generate_transaction():
    t = {
        "transaction_id": str(uuid.uuid4()),
        "store_id": f"STORE-{random.randint(100, 999)}",
        "item_count": random.randint(1, 999),
        "total_amount": round(random.uniform(5.00, 500.00), 2),
        "transaction_time": datetime.utcnow().isoformat(),
        "store_loc": random.choice(['DC', 'New York', 'New Jersey', 'Boston', 'Chicago', 'Las vegas', 'Toronto', 'Others'])
    }
    print(t)
    return t

# The bus ARN you provided
BUS_ARN = 'arn:aws:events:us-east-2:448033706053:event-bus/ba2512-petstore-ebs'

def send_to_ebs():
    try:
        for i in range(10):
            transaction = generate_transaction()
            response = ebs.put_events(
                Entries=[
                    {
                        'Source': 'com.petstore.checkout',   # Identifies the sender
                        'DetailType': 'TransactionCreated',  # Identifies the event type
                        'Detail': json.dumps(transaction),   # The JSON body
                        'EventBusName': BUS_ARN              # Your custom bus
                    }
                ]
            )

            print("Full response:", response)
            if response["FailedEntryCount"] > 0:
                print("❌ Some events failed")
            else:
                print("✅ Event successfully sent")
                
    except Exception as e:
        print(f"❌ Failed to send: {e}")

if __name__ == "__main__":
    send_to_ebs()





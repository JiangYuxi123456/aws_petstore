import boto3
import json
import uuid
import random
from datetime import datetime

session = boto3.Session(profile_name='pos_sqs_simulator', region_name='us-east-2')

sqs = session.client('sqs')

# New Queue URL
QUEUE_URL = "https://sqs.us-east-2.amazonaws.com/448033706053/ba2512-petstore-transactions"


def generate_transaction():
    t = {
        "transaction_id": str(uuid.uuid4()),
        "store_id": f"STORE-{random.randint(100, 999)}",
        "item_count": random.randint(1, 999),
        "total_amount": round(random.uniform(5.00, 500.00), 2),
        "transaction_time": datetime.utcnow().isoformat()
    }
    print(t)
    return t


def send_to_sqs():
    try:
        for i in range(10):
            transaction = generate_transaction()
            response = sqs.send_message(
                QueueUrl=QUEUE_URL,
                MessageBody=json.dumps(transaction)
            )

            print(f"✅ Transaction {transaction['transaction_id']} sent.")
            print("MessageId:", response["MessageId"])

    except Exception as e:
        print(f"❌ Failed to send: {e}")


if __name__ == "__main__":
    send_to_sqs()

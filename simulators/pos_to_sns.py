import boto3
import json
import uuid
import random
from datetime import datetime

session = boto3.Session(profile_name='pos_sqs_simulator', region_name='us-east-2')
sns = session.client('sns')

topic_arn = 'arn:aws:sns:us-east-2:448033706053:ba2512-petstore-stdtps-transactions'


def generate_transaction():
    t = {
        "transaction_id": str(uuid.uuid4()),
        "store_id": f"STORE-{random.randint(100, 999)}",
        "item_count": random.randint(1, 999),
        "total_amount": round(random.uniform(5.00, 500.00), 2),
        "transaction_time": datetime.utcnow().isoformat(),
        "store_loc": random.choice(['DC', 'New York', 'New Jersey', 'Boston', 'Chicago', 'Las vegas', 'Others'])
    }
    print(t)
    return t


def send_to_sns():
    try:
        for i in range(10):
            transaction = generate_transaction()
            sns.publish(TopicArn = topic_arn,
                        Message = json.dumps(transaction),
                        MessageAttributes={
                            'store_loc':{
                                'DataType': 'String',
                                'StringValue': transaction['store_loc']
                            }
                        })

            print(f"✅ Transaction {transaction['transaction_id']} sent.")
    
    except Exception as e:
        print(f"❌ Failed to send: {e}")


if __name__ == "__main__":
    send_to_sns()

# import boto3
# import json
# import uuid
# import random
# from datetime import datetime

# session = boto3.Session(
#     profile_name='pos_sqs_simulator',
#     region_name='us-east-2'
# )

# sns = session.client('sns')

# # 🔹 Replace with your SNS Topic ARN
# TOPIC_ARN = "arn:aws:sns:us-east-2:448033706053:ba2512-petstore-tps-transaction.fifo"


# def generate_transaction():
#     t = {
#         "transaction_id": str(uuid.uuid4()),
#         "store_id": f"STORE-{random.randint(100, 999)}",
#         "item_count": random.randint(1, 999),
#         "total_amount": round(random.uniform(5.00, 500.00), 2),
#         "transaction_time": datetime.utcnow().isoformat()
#     }
#     print(t)
#     return t


# def publish_to_sns():
#     try:
#         for i in range(10):
#             transaction = generate_transaction()

#             response = sns.publish(
#                 TopicArn=TOPIC_ARN,
#                 Message=json.dumps(transaction),
#                 MessageGroupId=transaction["store_id"],  # REQUIRED for FIFO
#                 MessageDeduplicationId=transaction["transaction_id"]  # Recommended
#             )

#             print(f"✅ Published {transaction['transaction_id']}")
#             print("MessageId:", response["MessageId"])

#     except Exception as e:
#         print(f"❌ Failed to publish: {e}")


# if __name__ == "__main__":
#     publish_to_sns()
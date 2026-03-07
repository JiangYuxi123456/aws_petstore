import boto3
import json
import time
import random
from faker import Faker
import datetime

# --- CONFIGURATION ---
# Using your provided ARN to extract the stream name
STREAM_NAME = 'ba2512-input-stream'
REGION = 'us-east-2'

fake = Faker()
session = boto3.Session(profile_name='pos_sqs_simulator', region_name='us-east-2')
kinesis = session.client('kinesis', region_name=REGION)

def generate_iot_payload(sensor_id):
    """Generates a realistic IoT payload."""
    return {
        'sensor_id': f'sensor_{sensor_id}',
        'timestamp': fake.iso8601(),
        'temperature': round(random.uniform(22.0, 32.0), 2),
        'humidity': round(random.uniform(40.0, 70.0), 2),
        'status': random.choices(['OK', 'WARN', 'ERR'], weights=[85, 10, 5])[0],
        'event_time': datetime.datetime.now().isoformat()
    }

def run_producer():
    print(f"Connecting to KDS: {STREAM_NAME}...")
    try:
        while True:
            # Simulate one sensor sending data
            payload = generate_iot_payload(random.randint(1, 10))
            partition_key = payload['sensor_id']

            # Send to Kinesis
            response = kinesis.put_record(
                StreamName=STREAM_NAME,
                Data=json.dumps(payload),
                PartitionKey=partition_key
            )

            # Extract success metadata
            shard_id = response['ShardId']
            seq_num = response['SequenceNumber']

            print(f"SUCCESS | Sensor: {partition_key}")
            print(f"Shard ID: {shard_id}")
            print(f"Seq Num : {seq_num}")
            print("-" * 40)

            # 1 second time interval
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nProducer stopped by user.")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    run_producer()

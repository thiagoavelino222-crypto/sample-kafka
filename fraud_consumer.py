from kafka import KafkaConsumer
import json
import os

consumer = KafkaConsumer(
    'orders',
    bootstrap_servers=os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092'),
    group_id='fraud-detection',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest'
)

print("Fraud detection service listening...", flush=True)
for message in consumer:
    order = message.value
    status = "FLAGGED" if order['amount'] > 500 else "OK"
    print(f"Fraud check for order {order['order_id']}: ${order['amount']} - {status}", flush=True)

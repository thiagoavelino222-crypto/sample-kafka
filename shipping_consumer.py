from kafka import KafkaConsumer
import json
import os

consumer = KafkaConsumer(
    'orders',
    bootstrap_servers=os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092'),
    group_id='shipping-service',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest'
)

print("Shipping service listening...", flush=True)
for message in consumer:
    order = message.value
    print(f"Processing shipment for order {order['order_id']}: {order['items']}", flush=True)

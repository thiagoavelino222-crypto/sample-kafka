from kafka import KafkaProducer
import json
import time
import sys
import os
from datetime import datetime
from random import randint, choice

producer = KafkaProducer(
    bootstrap_servers=os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092'),
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
)

items = ['laptop', 'phone', 'book', 'headphones', 'tablet', 'monitor']
order_id = 1

print("Producing orders continuously...", flush=True)
while True:
    order = {
        'order_id': f'{order_id:03d}',
        'user_id': f'user{randint(100, 999)}',
        'amount': round(randint(10, 1500) + randint(0, 99) / 100, 2),
        'items': [choice(items)],
        'timestamp': datetime.now().isoformat()
    }
    producer.send('orders', value=order)
    print(f"Sent order: {order['order_id']}", flush=True)
    order_id += 1
    time.sleep(2)

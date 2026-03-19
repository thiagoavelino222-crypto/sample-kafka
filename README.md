# Kafka E-Commerce Application

Minimal Kafka application with order producer and two consumers.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start Kafka locally (requires Docker):
```bash
docker run -d --name kafka -p 9092:9092 apache/kafka:latest
```

## Run

1. Start consumers (in separate terminals):
```bash
python shipping_consumer.py
python fraud_consumer.py
```

2. Send orders:
```bash
python producer.py
```

## Architecture

- **Producer**: Sends order events to `orders` topic
- **Shipping Consumer**: Processes orders for shipment (group: `shipping-service`)
- **Fraud Consumer**: Checks orders for fraud (group: `fraud-detection`)

Each consumer group processes all messages independently.

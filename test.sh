#!/bin/bash
source venv/bin/activate

echo "=== Sending Orders ==="
python producer.py

echo -e "\n=== Shipping Consumer ==="
python shipping_consumer.py

echo -e "\n=== Fraud Detection Consumer ==="
python fraud_consumer.py

echo -e "\n✅ Test Complete!"

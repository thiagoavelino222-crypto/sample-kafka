#!/bin/bash

# Start Kafka if not running
if ! docker ps | grep -q kafka; then
    echo "Starting Kafka..."
    docker run -d --name kafka -p 9092:9092 apache/kafka:latest
    sleep 10
fi

# Create topic if needed
docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic orders --bootstrap-server localhost:9092 --if-not-exists


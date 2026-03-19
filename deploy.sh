#!/bin/bash

# Build Docker image
docker build -t kafka-ecommerce:latest .

# Apply Kubernetes manifests
kubectl apply -f k8s/producer.yaml
kubectl apply -f k8s/shipping-consumer.yaml
kubectl apply -f k8s/fraud-consumer.yaml

echo "Deployments created. Check status with:"
echo "  kubectl get pods"
echo "  kubectl logs -f deployment/producer"
echo "  kubectl logs -f deployment/shipping-consumer"
echo "  kubectl logs -f deployment/fraud-consumer"

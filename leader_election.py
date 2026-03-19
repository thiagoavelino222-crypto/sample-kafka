from kafka.admin import KafkaAdminClient

admin = KafkaAdminClient(bootstrap_servers='localhost:9092')

# Trigger leader election for partitions (NOT SUPPORTED in MSK Express)
partitions = [
    {'topic': 'orders', 'partition': 0},
    {'topic': 'orders', 'partition': 1}
]

admin.elect_leaders(partitions)
print("Leader election triggered for partitions")
admin.close()

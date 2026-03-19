from kafka.admin import KafkaAdminClient, ConfigResource, ConfigResourceType

admin = KafkaAdminClient(bootstrap_servers='localhost:9092')

# Get topic configurations
config_resource = ConfigResource(ConfigResourceType.TOPIC, 'orders')
configs = admin.describe_configs([config_resource])

for resource, config in configs.items():
    print(f"Topic: {resource.name}")
    for config_name, config_value in config.items():
        print(f"  {config_name}: {config_value.value}")

admin.close()

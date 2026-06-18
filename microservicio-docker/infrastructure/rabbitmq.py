import time
import pika
from config.settings import settings

class RabbitMqService:
    #Handles low-level message broker operations.
    def __init__(self):
        self.credentials = pika.PlainCredentials(settings.rabbitMqUser, settings.rabbitMqPassword)
        self.connectionParams = pika.ConnectionParameters(
            host=settings.rabbitMqHost, 
            credentials=self.credentials
        )

    def publishMessage(self, message: str) -> None:
        #Publishes a persistent message to the queue.
        connection = pika.BlockingConnection(self.connectionParams)
        channel = connection.channel()
        channel.queue_declare(queue=settings.queueName, durable=True)
        
        channel.basic_publish(
            exchange='',
            routing_key=settings.queueName,
            body=message,
            properties=pika.BasicProperties(delivery_mode=2)
        )
        connection.close()

    def startBackgroundConsumer(self) -> None:
        #Runs a continuous loop to consume messages in a separate thread.
        time.sleep(5)  # Grace period for broker startup
        try:
            connection = pika.BlockingConnection(self.connectionParams)
            channel = connection.channel()
            channel.queue_declare(queue=settings.queueName, durable=True)

            def messageCallback(ch, method, properties, body):
                print(f"[CONSUMER] Extracted: {body.decode()}")
                ch.basic_ack(delivery_tag=method.delivery_tag)

            channel.basic_consume(queue=settings.queueName, on_message_callback=messageCallback)
            print(f"[CONSUMER] Listening on queue: {settings.queueName}")
            channel.start_consuming()
        except Exception as error:
            print(f"[CONSUMER ERROR] Connection failed: {error}")
import threading
from fastapi import FastAPI, Query
from controllers.message_controller import MessageController
from infrastructure.rabbitmq import RabbitMqService


app = FastAPI(
    title="Clean Architecture API - UDLA",
    version="2.0.0"
)

# Core layer instances
messageController = MessageController()
rabbitMqService = RabbitMqService()

# Initialize background worker independently
threading.Thread(target=rabbitMqService.startBackgroundConsumer, daemon=True).start()

@app.get("/messageQueue", summary="Dispatches dynamic greetings via broker layers")
async def readMessageQueue(msj: str = Query(..., description="Student name parameter")):
    """Clean entrypoint delegating payload execution directly to the controller layer."""
    return await messageController.processGreeting(msj)
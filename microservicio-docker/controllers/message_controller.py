from fastapi import HTTPException
from infrastructure.rabbitmq import RabbitMqService

class MessageController:
    #Orchestrates business logic for message flows.
    def __init__(self):
        self.rabbitMqService = RabbitMqService()

    async def processGreeting(self, msj: str) -> dict:
        #Validates input, dispatches to broker, and builds the payload.
        if not msj or not msj.strip():
            raise HTTPException(status_code=400, detail="The 'msj' parameter cannot be empty.")
        
        formattedMessage = f"Hola {msj} desde gestor de colas"
        
        try:
            self.rabbitMqService.publishMessage(formattedMessage)
            return {"message": formattedMessage}
        except Exception as error:
            raise HTTPException(status_code=500, detail=f"Infrastructure dispatch failure: {str(error)}")
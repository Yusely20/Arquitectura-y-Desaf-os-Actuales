import azure.functions as func
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="hello", methods=["GET"])
def hello(req: func.HttpRequest) -> func.HttpResponse:
    
    nombre = req.params.get('msj')

    if not nombre:
        try:
            req_body = req.get_json()
        except ValueError:
            pass
        else:
            nombre = req_body.get('msj')

    nombre_final = nombre if nombre else "Invitado"

    
    return func.HttpResponse(
        body=json.dumps({"message": f"Hola {nombre_final} desde gestor de colas (Azure Serverless)"}),
        mimetype="application/json",
        status_code=200
    )
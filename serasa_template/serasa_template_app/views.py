import json
import datetime
from serasa_template_app.models import Serasa
from django.http.response import HttpResponseNotAllowed, JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt  
def serasa_webhook_criacao(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"], "Método não permitido")
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"message": "Erro ao receber o JSON"}, status=400)
    
    print(payload)
    uuid        = payload.get("uuid")
    devedor     = payload.get("debtorDocument")
    contrato    = payload.get("contract")
    cadus_key   = payload.get("cadusKey")
    cadus_serie = payload.get("cadusSerie")
    error       = payload.get("error", {})
    if error == None:
        status      = None
    else:
        status      = error.get("statusCode")
    if isinstance(status, str) and status.isdigit():
        status = int(status)

    sucesso = {200, 201, 202, 203}

    if error and not (status in sucesso or status == "" or status is None):        
        Serasa.objects.filter(
            debtor_document_number  = devedor,
            contract_number         = contrato
        ).update(
            error_message       = error.get("message"),
            error_status_code   = error.get("statusCode")
        )
    else:
        Serasa.objects.filter(
            cpf_cnpj                = devedor,
            contrato                = contrato
        ).update(
            uuid            = uuid,
            debt_date       = payload.get("debtDate"),
            cadus_key       = cadus_key,
            cadus_serie     = cadus_serie,
            debt_type       = payload.get("debtType"),
            creditor_area   = payload.get("creditorArea"),
            category_id     = payload.get("categoryId")
        )
        # PODE FAZER ASSIM OU SÓ JOGAR UM DELETE MESMO, TANTO FAZ
    return JsonResponse({"status": "Payload recebido com sucesso!"}, status=200)

@csrf_exempt
def serasa_webhook_delete(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'], 'Método não permitido')
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"message": "JSON inválido"}, status=400)

    print(payload)

    error       = payload.get("error", {})
    cpf_cnpj    = payload.get("debtor", {}).get("documentNumber")
    contrato    = payload.get("contractNumber") 
    uuid        = payload.get("uuid")
    cadus_key   = payload.get("cadusKey")
    cadus_serie = payload.get("cadusSerie")
    if error == None:
        status      = None
    else:
        status      = error.get("statusCode")
    if isinstance(status, str) and status.isdigit():
        status = int(status)

    sucesso = {200, 201, 202, 203}

    if error and not (status in sucesso or status == "" or status is None):
        Serasa.objects.filter(
            debtor_document_number   = payload.get("debtor", {}).get("documentNumber"),
            contract_number          = contrato
        ).update(
            error_message       = error.get("message", ""),
            error_status_code   = error.get("statusCode", "")
        )
    else:
        Serasa.objects.filter(
            debtor_document_number  = cpf_cnpj,
            contract_number         = contrato
        ).update(
            uuid                = uuid,
            cadus_key           = cadus_key,
            cadus_serie         = cadus_serie,
            error_message       = None,
            error_status_code   = None,
            status_contrato     = "Removido"
        )
    return JsonResponse({"status": "Payload recebido com sucesso!"}, status=200)
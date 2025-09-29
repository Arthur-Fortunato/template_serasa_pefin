import requests
import base64
from serasa_template_app.util import gerar_payload_inclusao
from serasa_template_app.dbacess import DbCON
from serasa_template_app.models import Serasa

def gerar_token():   
    client_id = 'SEU CLIENT_ID'
    client_secret ='SEU CLIENT_SECRET'  
        
    auth_string = f"{client_id}:{client_secret}"
    auth_bytes = auth_string.encode('utf-8')
    auth_base64 = base64.b64encode(auth_bytes).decode('utf-8')
    url = 'URL DO SERASA PARA AUTENTICAÇÃO'

    headers = {
        'Authorization': f'Basic {auth_base64}',
        'Content-Type': 'application/json'
    }

    response = requests.post(url, headers=headers)
    print(response.status_code)
    
    if response.status_code in [200,201,202,203]:
        try:
            data = response.json()
            return data['accessToken']
        except:
            print("Erro ao gerar token")
    else:
        print("Erro na requisição:")
        print("Status Code:", response.status_code)
        print("Resposta:", response.text)
        return None
    
def incluir_divida_pefin():
    url = "URL DE INCLUSÃO EM PRODUÇÃO DO SERASA AQUI"
    
    db                  = DbCON()
    resultados_query    = db.get_dados_para_envio()
    token               = gerar_token()
        
    header = {
        "Authorization": f"Bearer {token}",
        "Content-type" : "application/json"
    }
        
    payloads = gerar_payload_inclusao(resultados_query)
    for payload in payloads:
        resp    = requests.post(url=url, headers=header, json=payload)
        dados   = resp.json()
        if resp.status_code in [200, 201, 202, 203]:
            transaction_id = dados.get("transactionId")
            try:
                Serasa.objects.create(
                    debtor_document_number  = payload.get("documento_devedor"),
                    contract_number         = payload.get("num_contrato"),
                    value                   = payload.get("valor"),
                    transaction_id          = transaction_id
                )
                print(f"Registro criado com sucesso no banco: contrato={payload['num_contrato']}")
            except Exception as e:
                print(f"Erro ao salvar no banco para o contrato {payload['num_contrato']}: {e}")
        else:
            print(f"Erro Serasa {resp.status_code}: {dados}")
            
# FAZENDO O DELETE POR CONTRATO
def excluir_divida_pefin():
    db                  = DbCON()
    resultados_query    = db.remover_do_serasa()
    token               = gerar_token()
    
    for result in resultados_query:
        url     = "URL DE EXCLUSÃO EM PRODUÇÃO DO SERASA AQUI, O CONTRATO FAZ PARTE DA URL, ENTÃO LEMBRE-SE DE COLOCAR O CONTRATO AQUI TAMBÉM"
        header  = {
            "creditor-document" : result.get("contrato"),
            "debtor-document"   : result.get("debtor_document"),
            "reason"            : result.get("reason"),
            "type"              : "PEFIN",
            "Authorization"     : f"Bearer {token}"
        }
        
        resp    = requests.delete(url=url, headers=header) 
        dados   = resp.json()
        if resp.status_code in [200, 201, 202, 203]:
            transaction_id = dados.get("transactionId")
            Serasa.objects.filter(
                contrato                = result["contrato"],
                debtor_document_number  = result["debtor_document"]
            ).update(
                transaction_id = transaction_id
            )
        else:
            print(f"Erro {resp.status_code}: {resp.text}")
import datetime
def gerar_payload_inclusao(resultado_query): 
    payload_list = []
    for dicionario in resultado_query:
        payload = { 
            "value"         : dicionario['valor'], 
            "areaInformante": dicionario['area_info'], 
            "dueDate"       : dicionario['data_vencimento'].strftime("%Y-%m-%d") if isinstance(dicionario['data_vencimento'], (datetime.date, datetime.datetime)) else dicionario['data_vencimento'],
            "categoryId"    : dicionario['category_id'], 
            "debtor": { 
                "documentNumber": dicionario['documento_devedor'], 
                "name"          : dicionario['nome_devedor'], 
                "address": { 
                    "zipCode"       : dicionario['cep'], 
                    "addressLine"   : dicionario['logradouro'], 
                    "complement"    : dicionario['complemento'], 
                    "district"      : dicionario['bairro'], 
                    "city"          : dicionario['cidade'], 
                    "state"         : dicionario['estado'] 
                } 
            },  
            "debtorDigitalContact": { 
                "phoneAreaCode" : dicionario['ddd'], 
                "phoneNumber"   : dicionario['telefone'], 
                "email"         : dicionario['email'] 
            }, 
            "creditor": { 
                "documentNumber": dicionario['documento_credor'], 
                "name": dicionario['nome_empresa'] 
            }, 
            "contractNumber": dicionario['num_contrato'], 
            "debtType": "PEFIN" 
        }      
        payload_list.append(payload)
    return payload_list

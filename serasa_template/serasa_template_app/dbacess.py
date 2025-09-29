import mysql.connector
import datetime

class DbCON:
    
    def __init__(self):
        self.host_db    = 'SEU HOST DO DB'
        self.senha_db   = 'SUA SENHA DO DB'
        self.user_db    = 'SEU USUARIO(COM PERMISSAO DE FAZER ALTERAÇÕES NO DB)'
        self.db         = 'SEU DB'
        
    def conecta_db(self):
        try:
            conn = mysql.connector.connect(
                host        = self.host_db,
                database    = self.db,
                password    = self.senha_db,
                user        = self.user_db,
            )
            return conn
        except:
            print("falha de conexão no banco")
            return None
        
    def get_dados_para_envio(self):
        conn    = self.conecta_db()
        cursor  = conn.cursor()
        query   = """
            QUERY QUE PEGA OS CAMPOS PARA CRIAR O PAYLOAD DE INCLUSÃO
        """
        cursor.execute(query)
        dados_query = cursor.fetchall()
        dados       = []
        for row in dados_query:
            # ESSA PARTE É UM GUIA, PODE FAZER DO JEITO QUE ACHAR MELHOR 
            lista = list(row)
            documento_devedor     = lista[0]
            nome_devedor          = lista[1]
            num_contrato          = lista[2]
            valor                 = lista[3]
            area_informante       = lista[4]
            category_id           = lista[5]
            data_vencimento       = lista[6]
            ddd                   = lista[7]
            telefone              = lista[8]
            email                 = lista[9]
            cep                   = lista[10]
            logradouro            = lista[11]
            complemento           = lista[12]
            bairro                = lista[13]
            cidade                = lista[14]
            estado                = lista[15]
            documento_credor      = lista[16]
            nome_empresa          = lista[17]                        
                        
            json_retorno = {
                "valor"             : valor,
                "area_info"         : area_informante,
                "category_id"       : category_id,
                "documento_devedor" : documento_devedor,
                "nome_devedor"      : nome_devedor,
                "cep"               : cep,
                "logradouro"        : logradouro,
                "complemento"       : complemento,
                "bairro"            : bairro,
                "cidade"            : cidade,
                "estado"            : estado,
                "ddd"               : ddd,
                "telefone"          : telefone,
                "email"             : email,
                "documento_credor"  : documento_credor,
                "nome_empresa"      : nome_empresa,
                "num_contrato"      : num_contrato,
                "data_vencimento"   : data_vencimento
            }   
            dados.append(json_retorno)         
        return dados
    
    def remover_do_serasa(self):
        conn    = self.conecta_db()
        cursor  = conn.cursor()
        query = """
            QUERY QUE PEGA OS CAMPOS PARA CRIAR O PAYLOAD DE INCLUSÃO
        """
        cursor.execute(query)
        dados_query = cursor.fetchall()
        dados       = []
        for row in dados_query:
            lista = list(row)
            contract            = lista[1]
            creditor_document   = lista[2]
            debtor_document     = lista[3]
            reason              = lista[4] # CÓDIGO DE MOTIVO DE BAIXA
            
            json_retorno = {
                'contrato'          : contract,
                'creditor_document' : creditor_document,
                'debtor_document'   : debtor_document,
                'reason'            : reason  
            }
            dados.append(json_retorno)
        return dados
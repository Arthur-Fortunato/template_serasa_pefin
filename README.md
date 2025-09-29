# Template de acordo com o manual do serasa (Pefin)

O que faz:
- envia requests para o serasa
- recebe os webhooks
- salva os dados no banco de dados

## Tecnologias 

- Python
- Django
- MySQL (Pegando os dados para incluir e remover do Serasa)

### OBS:
Para quem for usar esse código, lembre-se de trocar as configurações do banco de dados no `settings.py`.

Quando for usar as funções no script é só fazer o seguinte (esse é o jeito que eu faço, fique a vontade para fazer de outras formas):

- cd serasa_template (ou o nome da pasta principal)
- python manage.py shell 
- from serasa_template_app.scripts.scripts import nome_da_função
- função()
from django.db import models

class Serasa(models.Model):
    # Estou fazendo de acordo com o payload Contato Digital e o hook recebido, qualquer coisa é só adaptar o que quiser para a sua tabela
    value                       = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True, db_column="value")
    area_informante             = models.CharField(blank=True, null=True, db_column="area_informante")
    due_date                    = models.DateField(db_column="due_date")
    category_id                 = models.CharField(blank=True, null=True, db_column="category_id")
    debtor_document_number      = models.CharField(max_length=15, blank=True, null=True, db_column="debtor_document_number")
    debtor_name                 = models.CharField(blank=True, null=True, db_column="debtor_name")
    debtor_address_zip_code     = models.CharField(blank=True, null=True, db_column="debtor_address_zip_code")
    debtor_address_line         = models.CharField(blank=True, null=True, db_column="debtor_address_line")
    debtor_address_complement   = models.CharField(blank=True, null=True, db_column="debtor_address_complement")
    debtor_address_district     = models.CharField(blank=True, null=True, db_column="debtor_address_district")
    debtor_address_city         = models.CharField(blank=True, null=True, db_column="debtor_address_city")
    debtor_address_state        = models.CharField(blank=True, null=True, db_column="debtor_address_state")
    debtor_phone_area_code      = models.IntegerField(blank=True, null=True, db_column="debtor_phone_area_code")
    debtor_phone_number         = models.IntegerField(blank=True, null=True, db_column="debtor_phone_number")
    debtor_email                = models.CharField(blank=True, null=True, db_column="debtor_email")
    creditor_document_number    = models.CharField(blank=True, null=True, db_column="creditor_document_number")
    creditor_name               = models.CharField(blank=True, null=True, db_column="creditor_name")
    contract_number             = models.CharField(blank=True, null=True, db_column="contract_number")
    uuid                        = models.CharField(blank=True, null=True, db_column="uuid")
    debt_date                   = models.DateField(db_column="debt_date")
    cadus_key                   = models.CharField(blank=True, null=True, db_column="cadus_key")
    cadus_serie                 = models.CharField(blank=True, null=True, db_column="cadus_serie")
    debt_type                   = models.CharField(blank=True, null=True, db_column="debt_type")
    creditor_area               = models.CharField(blank=True, null=True, db_column="debtor_name")
    error_message               = models.CharField(blank=True, null=True, db_column="error_message")
    error_status_code           = models.CharField(blank=True, null=True, db_column="error_status_code")
    transaction_id              = models.CharField(blank=True, null=True, db_column="transaction_id")
    status_contrato             = models.CharField(blank=True, null=True, db_column="status_contrato")
    
    def __str__(self):
        return f"{self.debtor_document_number} - {self.contract_number}"
    
    class Meta:
        managed  = False
        db_table = "SUA TABELA DO BANCO" 
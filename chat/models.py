from django.db import models
from django_cryptography.fields import encrypt

# Create your models here.

class WhatsAppMessage(models.Model):
    sender = models.CharField(max_length=255)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.content}"
    
class Respostas(models.Model):
    id_whatsapp = encrypt(models.CharField(max_length=255))
    numero = encrypt(models.CharField(max_length=255))
    nome = encrypt(models.CharField(max_length=255))
    dias=  encrypt(models.CharField(max_length=10, default='0'))
    resposta1 = encrypt(models.CharField())
    resposta2 = encrypt(models.CharField())
    resposta3 = encrypt(models.CharField())
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Respostas"
    
    def __str__(self):
        return f"{self.nome} (Resposta1: {self.resposta1}, Resposta2: {self.resposta2}, Resposta3: {self.resposta3})"

class Pacientes(models.Model):
    class TipoProcedimentoChoices(models.TextChoices):
        ORTOPEDIA = 'ORTOPEDIA', 'Ortopedia'
        GERAL = 'GERAL', 'Geral'
    nome = encrypt(models.CharField(max_length=255))
    numero = encrypt(models.CharField(max_length=255))
    data_procedimento = models.DateField(null=True, blank=True)
    tipo_procedimento = models.CharField(
        max_length=20,
        choices=TipoProcedimentoChoices.choices,
        default=TipoProcedimentoChoices.GERAL,
    )
    termo_de_consentimento = models.URLField(max_length=255, blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    modificado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Pacientes"
    
    def __str__(self):
        return f"{self.nome} ({self.numero})"
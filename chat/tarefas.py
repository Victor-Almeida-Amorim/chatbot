import requests
import datetime
from datetime import timedelta, date
from .models import Pacientes, Respostas
from .planilha import verificar_linha, criar_linha


def executar_envio_de_mensagens():
    hoje = date.today()
    pos_alta_dias = [7, 14, 21, 30, 60, 90]
    mensagens_enviadas_hoje = []

    pacientes_consentidos = Pacientes.objects.all()

    for paciente in pacientes_consentidos:
        for dias in pos_alta_dias:
            data_alvo = paciente.data_alta + timedelta(days=dias)

            if data_alvo == hoje:
                if not verificar_linha(paciente.numero):
                    criar_linha(paciente.numero, dias)
                    enviar_mensagem_whatsapp(
                        numero=paciente.numero,
                        nome=paciente.nome,
                        dias=dias
                    )
                break


def enviar_mensagem_whatsapp(numero: str, nome: str, dias: int) -> bool:

    url = 'http://localhost:8080/message/sendText/BotTest'
    headers = {
        "apikey": "429683C4C977415CAAFCCE10F7D57E11",
        "Content-Type": "application/json"
    }

    mensagem_texto = (
        f"Olá {nome},\n"
        f"Hoje fazem {dias} dias desde a sua alta hospitalar.\n\n"
        "Gostaríamos de saber como você está se sentindo. Podemos começar com o atendimento?\n\n"
        "Responda com SIM para começar a consulta ou CANCELAR para sair da pesquisa."
    )

    payload = {
        "number": str(numero),
        "text": mensagem_texto
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Lança uma exceção para respostas de erro (4xx ou 5xx)

        return True
    except requests.exceptions.RequestException as e:
        return False


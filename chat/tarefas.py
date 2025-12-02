import requests
import datetime
from datetime import timedelta, date
from .models import Pacientes, Respostas
from .planilha import verificar_linha, criar_linha


def executar_envio_de_mensagens():
    hoje = date.today()
    pos_alta_dias = [7, 14, 21, 30]
    pos_alta_dias_ortopedia = [7, 14, 21, 30, 60, 90]

    pacientes_consentidos = Pacientes.objects.all()

    for paciente in pacientes_consentidos:
        if paciente.tipo_procedimento=="GERAL":
            lista = pos_alta_dias
        else:
            lista = pos_alta_dias_ortopedia
        for dias in lista:
            data_alvo = paciente.data_procedimento + timedelta(days=dias)
            print(data_alvo)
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

    url = 'http://localhost:8080/message/sendText/Chatbot'
    headers = {
        "apikey": "429683C4C977415CAAFCCE10F7D57E11",
        "Content-Type": "application/json"
    }

    mensagem_texto = (
        f"Olá {nome}, aqui é sua enfermeira virtual de acompanhamento pós-cirúrgico. Quero saber com está sua recuperação. \n"
        f"Hoje completam {dias} dias desde a sua cirurgia.\n\n"
        "Vamos fazer algumas perguntas rápidas para monitorar sua recuperação.\n\n"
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


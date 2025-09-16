import datetime
from datetime import timedelta, date
import requests
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse, HttpRequest
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.apps import apps
import json
from .models import WhatsAppMessage, Respostas, Pacientes
from .planilha import criar_linha, deletar_linha, verificar_linha
    

def lista_mensagens(request):
    mensagens = WhatsAppMessage.objects.all()
    print(mensagens)
    return render(request, 'lista_mensagens.html', {'mensagens': mensagens})

@require_http_methods(["POST"])
@csrf_exempt
def receber(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            resposta = Respostas.objects.create(
                id_whatsapp=data["id"],
                numero=data["numero"],
                nome=data["nome"],
                dias=data["dias"],
                resposta1=data["resposta1"],
                resposta2=data["resposta2"],
                resposta3=data["resposta3"]
            )
            deletar_linha(data["numero"])
            return JsonResponse({"status": "ok", "mensagem": "Salvo com sucesso"})

        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'JSON inválido no corpo da requisição.'}, status=400)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': f'Ocorreu um erro inesperado: {str(e)}'}, status=500)
    return JsonResponse({"erro": "Método não permitido"}, status=405)
    
def enviar_mensagens(request):
    lista_pacientes = Pacientes.objects.all()
    lista = []
    for paciente in lista_pacientes:
        if paciente.consentimento:
            hoje = datetime.date.today()
            pos_alta = [7, 14, 21, 30, 60, 90]
            for dias in pos_alta:
                teste = paciente.data_alta + timedelta(days=dias)
                if teste == hoje:
                    requisicao = HttpRequest()
                    requisicao.method = 'POST'
                    requisicao.POST = {
                        "numero": paciente.numero,
                        "nome": paciente.nome,
                        "dias": dias
                    }
                    if not verificar_linha(paciente.numero):
                        criar_linha(paciente.numero, dias)
                        enviar_mensagem_whatsapp(requisicao)
                        lista.append({
                            "nome": paciente.nome,
                            "numero": paciente.numero,
                            "dias": dias,
                            "data_alta": paciente.data_alta.strftime("%d/%m/%Y")
                        })
                    
    return JsonResponse({"status": "ok", "mensagem": lista}, status=200)

@require_http_methods(["POST"])
def enviar_mensagem_whatsapp(request):
    numero = request.POST.get('numero')
    nome = request.POST.get('nome')
    dias = request.POST.get('dias')
    
    url = 'http://localhost:8080/message/sendText/BotTest'

    payload = {
        "number":f"{numero}",
        "text":f"Olá {nome},\nHoje fazem {dias} dias desde a sua alta hospitalar.\n\nGostaríamos de saber como você está se sentindo. Podemos começar com o atendimento?\n\nResponda com SIM, NÃO ou CANCELAR."
    }
    headers = {
        "apikey": "429683C4C977415CAAFCCE10F7D57E11",
        "Content-Type": "application/json"
    }
        
    try:
        response = requests.request("POST", url, json=payload, headers=headers)
        response.raise_for_status() 
        return JsonResponse(response.json())
    except requests.exceptions.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["DELETE"])
def cancelar(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            numero = data.get("numero")
            Pacientes.objects.filter(numero=numero).delete()
            Respostas.objects.filter(numero=numero).delete()
            deletar_linha(numero)   
            return JsonResponse({"status": "ok", "mensagem": "Dados excluídos com sucesso"})

        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'JSON inválido no corpo da requisição.'}, status=400)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': f'Ocorreu um erro inesperado: {str(e)}'}, status=500)
    return JsonResponse({"erro": "Método não permitido"}, status=405)

def teste_cron(request):
    print("Teste de cron job executado com sucesso!")
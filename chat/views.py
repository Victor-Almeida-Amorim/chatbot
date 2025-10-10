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

@csrf_exempt
@require_http_methods(["DELETE"])
def cancelar(request):
    try:
        data = json.loads(request.body)
        numero = data.get("numero")
        for paciente in Pacientes.objects.all():
            if paciente.numero == numero:
                paciente.delete()
        for respsota in Respostas.objects.all():
            respsota.delete()
        deletar_linha(numero)
        return JsonResponse({"status": "ok", "mensagem": "Dados excluídos com sucesso"})

    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'JSON inválido no corpo da requisição.'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': f'Ocorreu um erro inesperado: {str(e)}'}, status=500)

def teste_cron(request):
    print("Teste de cron job executado com sucesso!")
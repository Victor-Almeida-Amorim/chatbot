import logging
from django.conf import settings
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger
from django.core.management.base import BaseCommand
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution
from django_apscheduler import util
from chat.tarefas import executar_envio_de_mensagens
from apscheduler.triggers.cron import CronTrigger

logger = logging.getLogger(__name__)

@util.close_old_connections
def delete_old_job_executions(max_age=604_800):
    DjangoJobExecution.objects.delete_old_job_executions(max_age)

class Command(BaseCommand):
    help = "Inicia o agendador de tarefas do apscheduler."

    def handle(self, *args, **options):
        scheduler = BlockingScheduler(timezone=settings.TIME_ZONE)
        scheduler.add_jobstore(DjangoJobStore(), "default")

        scheduler.add_job(
            executar_envio_de_mensagens,
            trigger=IntervalTrigger(seconds=10), #trigger=CronTrigger(hour=8, minute=30),
            id="minha_tarefa_agendada",
            max_instances=1,
            replace_existing=True,
        )
        logger.info("Adicionada tarefa 'minha_tarefa_agendada'.")

        scheduler.add_job(
            delete_old_job_executions,
            trigger=IntervalTrigger(days=7),
            id="delete_old_job_executions",
            max_instances=1,
            replace_existing=True,
        )
        logger.info("Adicionada tarefa de limpeza de execuções antigas.")

        try:
            logger.info("Iniciando o agendador...")
            scheduler.start()
        except KeyboardInterrupt:
            logger.info("Parando o agendador...")
            scheduler.shutdown()
            logger.info("Agendador parado com sucesso!")
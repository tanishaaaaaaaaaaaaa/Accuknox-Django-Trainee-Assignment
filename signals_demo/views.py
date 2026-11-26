import threading
import time

from django.db import transaction
from django.http import JsonResponse

from .models import AuditLog, Note
from .signals import demo_signal
from .shapes import Rectangle


def q1_sync_or_async(request):
    log = []
    start = time.time()

    log.append("caller: before send")
    demo_signal.send(sender=None, log=log, threads={})
    log.append("caller: after send")

    return JsonResponse({
        "log": log,
        "elapsed_seconds": round(time.time() - start, 2),
        "answer": "SYNCHRONOUS",
    })


def q2_same_thread(request):
    threads = {"caller": threading.current_thread().name}
    demo_signal.send(sender=None, log=[], threads=threads)

    return JsonResponse({
        "threads": threads,
        "same_thread": threads["caller"] == threads["receiver"],
    })


def q3_same_transaction(request):
    Note.objects.all().delete()
    AuditLog.objects.all().delete()

    try:
        with transaction.atomic():
            Note.objects.create(text="hello")  # post_save receiver creates an AuditLog
            inside = {"notes": Note.objects.count(), "audit_logs": AuditLog.objects.count()}
            raise RuntimeError("force a rollback")
    except RuntimeError:
        pass

    after = {"notes": Note.objects.count(), "audit_logs": AuditLog.objects.count()}
    return JsonResponse({
        "inside_transaction": inside,   # expect 1 and 1
        "after_rollback": after,        # expect 0 and 0
        "answer": "SAME TRANSACTION" if after["audit_logs"] == 0 else "DIFFERENT TRANSACTION",
    })


def rectangle_demo(request):
    return JsonResponse({"items": list(Rectangle(10, 5))})
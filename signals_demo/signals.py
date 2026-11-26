import threading
import time

from django.db.models.signals import post_save
from django.dispatch import Signal, receiver

from .models import AuditLog, Note

# Custom signal used for Q1 and Q2
demo_signal = Signal()


@receiver(demo_signal)
def slow_receiver(sender, **kwargs):
    log = kwargs["log"]
    log.append("receiver: started")
    time.sleep(3)  
    log.append("receiver: finished")

    # For Q2: record which thread the receiver runs in
    kwargs["threads"]["receiver"] = threading.current_thread().name


# Used for Q3: runs automatically whenever a Note is saved
@receiver(post_save, sender=Note)
def note_saved(sender, instance, **kwargs):
    AuditLog.objects.create(message=f"Note saved: {instance.text}")
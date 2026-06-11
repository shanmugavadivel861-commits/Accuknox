from django.db.models.signals import post_save
from django.dispatch import receiver
import time
import threading
from .models import Customer, AuditLog, Users

#question 1 
@receiver(post_save, sender=Customer)
def order(sender, instance, **kwargs):

    
    print("Invoice Start")

    time.sleep(5)

    print("Invoice Generated")


#question 2
@receiver(post_save, sender=Users)
def registration(sender, instance, **kwargs):

    print("Verified ID:", threading.get_ident())

    




#question 3
@receiver(post_save, sender=Customer)
def account_transaction(sender, instance, **kwargs):

    AuditLog.objects.create(
        message=f"Customer {instance.name} created"
    )
    print("Audit Log Created")



    



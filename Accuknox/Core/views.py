from django.http import HttpResponse 
from .models import Customer 
from .models import Users
from .models import AuditLog
import threading

from django.db import transaction

#question 1
def order(request):

    print("Order Save")

    Customer.objects.create(name="shanmugavadivel")

    print("After Save")

    return HttpResponse("Done")


#question 2
def new_user(request):

    print("Initial ID:", threading.get_ident())

    Users.objects.create(name="shanmugavadivel")

    return HttpResponse("Done")



#question 3
def transaction_test(request):

    try:
        with transaction.atomic():

            Customer.objects.create(name="Shanmugavadivel")
            

            raise Exception("Force Rollback")

    except Exception:
        pass

    return HttpResponse("Rollback Tested")




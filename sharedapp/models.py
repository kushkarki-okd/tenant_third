from django.db import models
from django_tenants.models import TenantMixin,DomainMixin
# Create your models here.
class Client(TenantMixin):
    name = models.CharField(max_length=100)  # e.g., "Client A"
    paid_until = models.DateField(null=True,blank=True)  # For subscription tracking
    on_trial = models.BooleanField(default=True)
    created_on = models.DateField(auto_now_add=True)

    # Required for django-tenants: auto-creates schema on save
    auto_create_schema = True               

    def __str__(self):
        return self.name

class Domain(DomainMixin):
    pass    
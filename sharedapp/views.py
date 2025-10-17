from django.shortcuts import render, redirect
from sharedapp.models import Client, Domain
from django.db import transaction

def home_sh(request):
    NIP_IO_ROOT = "127.0.0.1.nip.io"

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create":
            name = request.POST.get("name")
            subdomain = request.POST.get("subdomain")

            # check if tenant already exists
            if Client.objects.filter(schema_name=subdomain).exists():
                # optionally just redirect instead of error
                return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

            # create inside a transaction so partial errors roll back
            with transaction.atomic():
                tenant = Client(schema_name=subdomain, Name=name)
                tenant.save()               # adds row to sharedapp_client
                

                Domain.objects.create(
                    domain=f"{subdomain}.{NIP_IO_ROOT}",
                    tenant=tenant,
                    is_primary=True
                )

            return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

        elif action == "enter":
            subdomain = request.POST.get("subdomain")
            return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

    return render(request, "home_sh.html")

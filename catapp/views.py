from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from django.core.paginator import Paginator
from .models import CatFact
import csv
import requests
from openpyxl import Workbook

def cat_fact(request):
    url = "https://catfact.ninja/fact"
    response = requests.get(url).json()
    fact = response["fact"]
    return render(request, "catapp/cat_fact.html", {"fact": fact})


def save_fact(request):
    if request.method == "POST":
        fact_text = request.POST.get("fact")
        CatFact.objects.create(fact=fact_text)
        messages.success(request, "Cat fact saved successfully!")
        return redirect("saved-facts")
    return redirect("/")


def delete_fact(request, id):
    fact = get_object_or_404(CatFact, id=id)
    fact.delete()
    messages.success(request, "Cat fact deleted successfully!")
    return redirect("saved-facts")


def saved_facts(request):
    fact_list = CatFact.objects.all().order_by("-created_at")

    paginator = Paginator(fact_list, 6) 
    page_number = request.GET.get("page")
    facts = paginator.get_page(page_number)

    return render(request, "catapp/saved_facts.html", {"facts": facts})

def export_facts_csv(request):
    facts = CatFact.objects.all()

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="cat_facts.csv"'

    writer = csv.writer(response)
    writer.writerow(["ID", "Fact", "Date Saved"])

    for fact in facts:
        writer.writerow([fact.id, fact.fact, fact.created_at])

    return response

def export_facts_excel(request):
    facts = CatFact.objects.all()

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Cat Facts"

    sheet.append(["ID", "Fact", "Date Saved"])

    for fact in facts:
        sheet.append([fact.id, fact.fact, fact.created_at.strftime("%Y-%m-%d %H:%M")])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="cat_facts.xlsx"'

    workbook.save(response)
    return response
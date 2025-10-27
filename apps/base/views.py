# regions/views.py
import json
from django.http import HttpResponse
from django.urls import reverse
from .models import Oblast, Raion, Aiyl, Village
from django.shortcuts import render

def products_js(request):
    # Сформируем структуры в том виде, в котором их использует фронтенд
    oblast_list = []
    for o in Oblast.objects.all():
        oblast_list.append({
            "title": o.title,
            "image": o.image or ""  # если пусто
        })

    raion_list = []
    # по фронту: raion объекты имеют { title: oblastTitle, text: raionName }
    for r in Raion.objects.select_related('oblast').all():
        raion_list.append({
            "title": r.oblast.title,
            "text": r.text
        })

    aiyl_list = []
    # фронт ищет aiyl объекты где a.text === selectedRaion, использует subtext
    for a in Aiyl.objects.select_related('raion').all():
        aiyl_list.append({
            "text": a.raion.text,   # район
            "subtext": a.subtext    # айыл аймак
        })

    aiyl2_list = []
    # фронт в aiyl2 ищет { subtext: selectedAiyl, aiyl: villageName }
    for v in Village.objects.select_related('aiyl').all():
        aiyl2_list.append({
            "subtext": v.aiyl.subtext,
            "aiyl": v.aiyl_name
        })

    # JSON dumps с ensure_ascii=False, чтобы кириллица была нормальной
    js = (
        "export const oblast = " + json.dumps(oblast_list, ensure_ascii=False) + ";\n"
        "export const raion = " + json.dumps(raion_list, ensure_ascii=False) + ";\n"
        "export const aiyl = " + json.dumps(aiyl_list, ensure_ascii=False) + ";\n"
        "export const aiyl2 = " + json.dumps(aiyl2_list, ensure_ascii=False) + ";\n"
    )
    return HttpResponse(js, content_type="application/javascript; charset=utf-8")


def index(request):
    return render(request, "index.html")

def main_page(request):
    return render(request, "main.html")

def aiyl_page(request):
    return render(request, "aiyl.html")

def aiyl2_page(request):
    return render(request, "aiyl2.html")

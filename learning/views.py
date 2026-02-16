from django.shortcuts import render
from django.http import JsonResponse

def home(request):
    return JsonResponse({"message": "Silent Skill Gap AI Backend Running"})

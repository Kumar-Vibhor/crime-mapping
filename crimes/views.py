from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Crimei
from .serializers import serializer

@api_view(['GET'])


# Create your views here.

def crimelist(request) :
    crimenew = Crimei.objects.all()
    crimeserializer = serializer(crimenew,many=True)
    return Response(crimeserializer.data)

def map(request):
    return render(request,'map.html')

def heatmap(request):
    return render(request,'heatmap.html')

def dashboard(request):
    return render(request,'dashboard.html')

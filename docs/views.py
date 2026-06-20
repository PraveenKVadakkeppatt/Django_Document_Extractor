from django.http import HttpResponse
from docs import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

def home(request):
    return HttpResponse("Hello Document Extractor API")


@api_view(['POST'])
def add_document(request):
    serializer = serializers.DoumentSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'Dcument added successfuly', 'data':serializer.data}, status = status.HTTP_201_CREATED) 
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




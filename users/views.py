from django.shortcuts import render, HttpResponse, redirect
from .models import user
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import UserSerializer
from rest_framework.views import APIView

# Create your views here.

def home(request):
    if request.method == 'POST':

        data = request.POST
        serializer = UserSerializer(data = data)
        if not serializer.is_valid():
            return Response({
                "message" : "something went wrong",
                "errors" : serializer.errors,
            })
        serializer.save()

        # print(name, email, age, gender)

        # users.objects.create(
        #     name = name,
        #     age = age,
        #     gender = gender,
        #     email = email,
        # )
        
        # return redirect('success')


    return render(request, 'home.html')

# def submit(request):
#     return HttpResponse("yessss")
# @api_view()
# def get_user(request):
#     queryset = user.objects.all()
#     serializer = UserSerializer(queryset, many=True)
#     return Response({
#         'data': serializer.data
#         })

class userd(APIView):
    def get(self, request):
        queryset = user.objects.all()
        serializer = UserSerializer(queryset, many=True)
        return Response({
            'data': serializer.data
        })
    def post(self, request):
        data = request.data
        serializer = UserSerializer(data = data)
        if not serializer.is_valid():
            return Response({
                "message" : "something went wrong",
                "errors" : serializer.errors,
            })
        serializer.save()
        return Response({
            "message" : "data posted",
            "data" : serializer.data
        })
    def put(self, request):
        return Response({
            "message" : "this is a put method"
        })
    def patch(self, request):
        data = request.data
        if not data.get('name'):
            return Response({
                "message" : "something went wrong",
                "errors" : "name is required",
            })
        update = user.objects.get(name = data.get('name'))
        serializer = UserSerializer(update, data =data, partial=True)

        if not serializer.is_valid():
            return Response({
                "message" : "something went wrong",
                "errors" : serializer.errors,
            })
        serializer.save()
        return Response({
            'data': serializer.data
        })
    
    def delete(self, request):
        data = request.data
        if not data.get('name'):
            return Response({
                "message" : "something went wrong",
                "errors" : "name is required",
            })
        update = user.objects.get(name = data.get('name')).delete()
        return Response({
            'message': "data deleted successfully"
        })

from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


# REGISTER API
@api_view(['POST'])
def register(request):
    username = request.data.get("username")
    password = request.data.get("password")

    # Check empty fields
    if not username or not password:
        return Response(
            {"error": "Username and password required"},
            status=400
        )

    # Check existing user
    if User.objects.filter(username=username).exists():
        return Response(
            {"error": "User already exists"},
            status=400
        )

    # Create user
    User.objects.create_user(
        username=username,
        password=password
    )

    return Response({
        "message": "User registered successfully"
    })


# LOGIN API
@api_view(['POST'])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = User.objects.filter(username=username).first()

    if user and user.check_password(password):

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })

    return Response({
        "error": "Invalid username or password"
    }, status=401)


# CHAT PAGE
def chat_page(request):
    return render(request, "chat.html")




@api_view(['GET'])
def user_list(request):

    users = User.objects.all().values('id', 'username')

    return Response(users)
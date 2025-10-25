from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SendCodeSerializer, VerifyCodeSerializer
from .models import Users


class SendCodeAPIView(APIView):
    """
    1-bosqich: Telefon raqam yuboriladi -> 5 xonali kod qaytariladi (1 daqiqa amal qiladi)
    """
    def post(self, request):
        serializer = SendCodeSerializer(data=request.data)
        if serializer.is_valid():
            phone = serializer.validated_data["phone"]
            data = serializer.data
            data["phone"] = phone
            return Response(data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VerifyCodeAPIView(APIView):
    """
    2-bosqich: Foydalanuvchi kodni kiritadi -> agar to‘g‘ri bo‘lsa user yaratiladi
    """
    def post(self, request):
        serializer = VerifyCodeSerializer(data=request.data)
        if serializer.is_valid():
            phone = serializer.validated_data["phone"]
            return Response(
                {"message": "Telefon raqam tasdiqlandi"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
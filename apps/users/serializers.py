import random
from django.utils import timezone
from datetime import timedelta
from rest_framework import serializers
from django.core.cache import cache


class SendCodeSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=20)
    verify_sms = serializers.SerializerMethodField(read_only=True)

    def get_verify_sms(self, obj):
        code = random.randint(10000, 99999)
        expire_time = timezone.now() + timedelta(minutes=1)
        cache.set(f"sms_{obj['phone']}", code, timeout=60)
        return {
            "code": code,
            "expires_at": expire_time.strftime("%H:%M:%S")
        }



class VerifyCodeSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=20)
    code = serializers.IntegerField()

    def validate(self, attrs):
        phone = attrs.get("phone")
        code = attrs.get("code")

        cached_code = cache.get(f"sms_{phone}")
        if cached_code is None:
            raise serializers.ValidationError("Kod muddati tugagan yoki mavjud emas.")
        if cached_code != code:
            raise serializers.ValidationError("Kod noto‘g‘ri.")
        return attrs

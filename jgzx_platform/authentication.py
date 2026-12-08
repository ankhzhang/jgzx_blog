from datetime import timedelta

from django.conf import settings
from django.utils import timezone
from rest_framework.authentication import TokenAuthentication
from rest_framework.exceptions import AuthenticationFailed


class ExpiringTokenAuthentication(TokenAuthentication):
    def authenticate_credentials(self, key):
        user, token = super().authenticate_credentials(key)
        expires_at = token.created + timedelta(seconds=settings.LOGIN_MAX_AGE_SECONDS)
        if timezone.now() >= expires_at:
            raise AuthenticationFailed('登录已过期，请重新登录')
        return user, token

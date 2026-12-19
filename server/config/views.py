from urllib.parse import urljoin

from django.conf import settings
from django.contrib.auth import get_user_model, login
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import AccessToken


def _current_user(request):
    """Resolve either a normal Django session or the frontend JWT cookie."""
    if request.user.is_authenticated:
        return request.user

    cookie_name = settings.REST_AUTH.get("JWT_AUTH_COOKIE", "access_token")
    raw_token = request.COOKIES.get(cookie_name)
    if not raw_token:
        return None

    try:
        token = AccessToken(raw_token)
        user_id = token.get(settings.SIMPLE_JWT["USER_ID_CLAIM"])
    except TokenError:
        return None

    return get_user_model().objects.filter(pk=user_id, is_active=True).first()


def _frontend_url(path):
    return urljoin(f"{settings.FRONTEND_URL}/", path.lstrip("/"))


def home(request):
    user = _current_user(request)
    context = {
        "user": user,
        "login_url": "/admin/login/",
        "learn_url": _frontend_url("learn"),
    }

    if user and user.role in {"ADMIN", "TEACHER"}: # type: ignore
        context["panel_url"] = "/admin/access/"
        context["panel_label"] = (
            "Open admin panel" if user.role == "ADMIN" else "Open teacher panel" # type: ignore
        )
        context["panel_description"] = (
            "Manage users and platform content."
            if user.role == "ADMIN" # type: ignore
            else "Manage your course content and lessons."
        )

    return render(request, "home.html", context)


def admin_access(request):
    """Turn a valid frontend JWT login into a Django Admin session."""
    user = _current_user(request)
    if not user:
        return redirect(_frontend_url("login"))

    if user.role not in {"ADMIN", "TEACHER"}: # type: ignore
        return HttpResponseForbidden("This area is only available to administrators and teachers.")

    if not user.is_staff:
        return HttpResponseForbidden(
            "This user needs Django staff access before it can use the admin panel."
        )

    login(request, user, backend="django.contrib.auth.backends.ModelBackend")
    return redirect("/admin/")

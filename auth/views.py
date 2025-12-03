from django.shortcuts import render

# Create your views here.
# app/views.py
from django.http import JsonResponse
from utils.errors import (
    AuthenticationError,
    NotFoundError,
    BadRequestError,
    ConflictError,
    InternalServerError,
    RedirectError
)
from django.core.exceptions import ValidationError

def ok_view(request):
    return JsonResponse({"ok": True})

def raise_auth(request):
    raise AuthenticationError()  # returns 401

def raise_notfound(request):
    raise NotFoundError(msg="User with given id not found", err={"id": ["not_found"]})

def raise_badrequest(request):
    raise BadRequestError(msg="Invalid input", err={"email": ["invalid format"]})

def raise_conflict(request):
    raise ConflictError(msg="Email already exists", err={"email": ["duplicate"]})

def raise_server(request):
    raise InternalServerError(msg="Unexpected processing error")

def raise_validation(request):
    # simulate Django ValidationError
    raise ValidationError({"name": ["This field is required."], "age": ["Must be integer."]})

def raise_redirect(request):
    # rarely used for APIs; demonstration only
    raise RedirectError(msg="Go to new location", status=302, err={"location": ["/new-url"]})

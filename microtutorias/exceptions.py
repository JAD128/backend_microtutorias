from django.http import Http404
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        response.data = {
            "success": False,
            "status_code": response.status_code,
            "message": _message_for_response(response.data),
            "errors": response.data,
        }
        return response

    if isinstance(exc, Http404):
        return _error_response("Recurso no encontrado.", status.HTTP_404_NOT_FOUND)

    if isinstance(exc, PermissionDenied):
        return _error_response("No tienes permisos para realizar esta accion.", status.HTTP_403_FORBIDDEN)

    return _error_response("Error interno del servidor.", status.HTTP_500_INTERNAL_SERVER_ERROR)


def _message_for_response(data):
    if isinstance(data, dict):
        detail = data.get("detail")
        if detail:
            return str(detail)
        return "La solicitud tiene errores de validacion."
    if isinstance(data, list):
        return "La solicitud tiene errores de validacion."
    return str(data)


def _error_response(message, status_code):
    from rest_framework.response import Response

    return Response(
        {
            "success": False,
            "status_code": status_code,
            "message": message,
            "errors": None,
        },
        status=status_code,
    )

from django.http import JsonResponse
from .implementacion import CanalEmail, CanalSMS
from .abstraccion import NotificacionNormal, NotificacionUrgente

CANALES = {"email": CanalEmail, "sms": CanalSMS}
NOTIFICACIONES = {"normal": NotificacionNormal, "urgente": NotificacionUrgente}


def enviar_notificacion(request, tipo_notificacion: str, tipo_canal: str):
    canal_class = CANALES.get(tipo_canal)
    notificacion_class = NOTIFICACIONES.get(tipo_notificacion)

    if not canal_class or not notificacion_class:
        return JsonResponse({"error": "Tipo de canal o notificación no válido"}, status=400)

    # El cliente conecta la implementación con la abstracción
    canal = canal_class()
    notificacion = notificacion_class(canal)

    mensaje = "Revisar el estado del sistema."
    resultado = notificacion.notificar(mensaje)

    return JsonResponse({"resultado": resultado})
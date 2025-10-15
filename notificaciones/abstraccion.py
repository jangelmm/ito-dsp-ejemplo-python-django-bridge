from abc import ABC, abstractmethod
from .implementacion import CanalDeEnvio

class Notificacion(ABC):
    def __init__(self, canal: CanalDeEnvio):
        self._canal = canal  # El puente

    @abstractmethod
    def notificar(self, mensaje: str) -> str:
        pass

class NotificacionUrgente(Notificacion):
    def notificar(self, mensaje: str) -> str:
        return self._canal.enviar_mensaje("URGENTE!", mensaje)

class NotificacionNormal(Notificacion):
    def notificar(self, mensaje: str) -> str:
        return self._canal.enviar_mensaje("Informativo", mensaje)
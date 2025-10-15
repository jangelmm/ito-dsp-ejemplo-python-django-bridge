from abc import ABC, abstractmethod

class CanalDeEnvio(ABC):
    @abstractmethod
    def enviar_mensaje(self, asunto: str, mensaje: str) -> str:
        pass

class CanalEmail(CanalDeEnvio):
    def enviar_mensaje(self, asunto, mensaje):
        return f"Email enviado con asunto '{asunto}': '{mensaje}'"

class CanalSMS(CanalDeEnvio):
    def enviar_mensaje(self, asunto, mensaje):
        return f"SMS enviado: '{mensaje}'"
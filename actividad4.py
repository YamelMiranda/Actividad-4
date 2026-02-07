from datetime import datetime, timedelta
from enum import Enum

# Enumeraciones

class EstadoTarea(Enum):
    CREADA = "Creada"
    PUBLICADA = "Publicada"
    ENTREGADA = "Entregada"
    CALIFICADA = "Calificada"
    ARCHIVADA = "Archivada"


class Semaforo(Enum):
    VERDE = "🟢 Verde"
    AMARILLO = "🟡 Amarillo"
    ROJO = "🔴 Rojo"
    GRIS = "⚪ Gris"


# Clases 

class Tarea:
    def __init__(self, id_tarea, titulo, fecha_limite):
        self.id = id_tarea
        self.titulo = titulo
        self.fecha_creacion = datetime.now()
        self.fecha_limite = fecha_limite
        self.estado = EstadoTarea.CREADA

    def publicar(self):
        self.estado = EstadoTarea.PUBLICADA


class Entrega:
    def __init__(self, tarea, estudiante_id):
        self.tarea = tarea
        self.estudiante_id = estudiante_id
        self.fecha_entrega = datetime.now()
        self.a_tiempo = self.fecha_entrega <= tarea.fecha_limite


class Calificacion:
    def __init__(self, entrega, nota, observaciones=""):
        self.entrega = entrega
        self.nota = nota
        self.observaciones = observaciones
        self.fecha_calificacion = datetime.now()


#Lógica semáforo

def calcular_semaforo(tarea, entrega=None):
    ahora = datetime.now()

    if tarea.estado == EstadoTarea.PUBLICADA:
        dias_restantes = (tarea.fecha_limite - ahora).days

        if dias_restantes > 2:
            return Semaforo.VERDE
        elif dias_restantes >= 0:
            return Semaforo.AMARILLO
        else:
            return Semaforo.ROJO

    if tarea.estado == EstadoTarea.ENTREGADA:
        if entrega and entrega.a_tiempo:
            return Semaforo.VERDE
        else:
            return Semaforo.ROJO

    if tarea.estado == EstadoTarea.CALIFICADA:
        return Semaforo.VERDE

    if tarea.estado == EstadoTarea.ARCHIVADA:
        return Semaforo.GRIS


#ejemplo de caso de uso

if __name__ == "__main__":

    # Docente registra y publica una tarea
    tarea = Tarea(
        id_tarea=1,
        titulo="Actividad UML y Python",
        fecha_limite=datetime.now() + timedelta(days=1)
    )
    tarea.publicar()

    print("Tarea publicada:", tarea.titulo)
    print("Estado:", tarea.estado.value)
    print("Semáforo:", calcular_semaforo(tarea).value)
    print("-" * 40)

    # Estudiante envía la entrega
    entrega = Entrega(tarea, estudiante_id=101)
    tarea.estado = EstadoTarea.ENTREGADA

    print("Entrega realizada por estudiante:", entrega.estudiante_id)
    print("¿Entrega a tiempo?:", entrega.a_tiempo)
    print("Semáforo:", calcular_semaforo(tarea, entrega).value)
    print("-" * 40)

    # Docente califica la entrega
    calificacion = Calificacion(entrega, nota=95, observaciones="Excelente trabajo")
    tarea.estado = EstadoTarea.CALIFICADA

    print("Calificación registrada:", calificacion.nota)
    print("Observaciones:", calificacion.observaciones)
    print("Semáforo:", calcular_semaforo(tarea).value)
    print("-" * 40)

    # Archivado final
    tarea.estado = EstadoTarea.ARCHIVADA

    print("Tarea archivada")
    print("Estado final:", tarea.estado.value)
    print("Semáforo:", calcular_semaforo(tarea).value)

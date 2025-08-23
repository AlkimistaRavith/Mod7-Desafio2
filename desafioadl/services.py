from .models import Tarea, SubTarea

def imprimir_en_pantalla():
    tareas = Tarea.objects.filter(eliminada=False)

    for t in tareas:
        print(f"-- Tarea: {t.id} | Descripción: {t.descripcion}")
        if hasattr(t, "subtarea"):
            for s in t.subtarea.filter(eliminada=False).order_by("id"):
                print(f"|--- Sub Tarea {s.id} | Descripción: {s.descripcion}")


def crear_tarea(descripcion):
    tarea = Tarea(descripcion=descripcion)
    tarea.save()
    imprimir_en_pantalla()
    
def eliminar_tarea(id):
    Tarea.objects.filter(id=id).update(eliminada=True)
    SubTarea.objects.filter(tarea_id=id).update(eliminada=True)
    imprimir_en_pantalla()

def crear_sub_tarea(tarea_id, descripcion_subtarea):
    tarea_id = Tarea.objects.get(id=tarea_id)
    sub_tarea = SubTarea(tarea_id=tarea_id, descripcion=descripcion_subtarea)
    sub_tarea.save()
    imprimir_en_pantalla()

def eliminar_sub_tarea(sub_id):
    sub_tarea = SubTarea.objects.filter(id=sub_id)
    sub_tarea.update(eliminada=True)
    imprimir_en_pantalla()

def recuperar_tareas_y_sub_tareas():
    entrada = input("Ingresar <id Tarea, id Sub_Tarea> (ingresa 0 en Sub_Tarea, para recuperar solo la Tarea): ")
    id_tarea, id_sub = map(int, entrada.split(","))

    if id_sub == 0:
        # Recuperar la tarea
        Tarea.objects.filter(id=id_tarea).update(eliminada=False)
        
        print(f"Tarea {id_tarea} fue recuperada.")
    else:
        # Recuperar solo la subtarea
        Tarea.objects.filter(id=id_tarea).update(eliminada=False)
        SubTarea.objects.filter(id=id_sub, tarea_id=id_tarea).update(eliminada=False)
        print(f"Subtarea {id_sub} de la tarea {id_tarea} fue recuperada.")

    imprimir_en_pantalla()

#Esto es para eliminar definitivamente usando delete (queda deshabilitado para evitar borrar datos)
""" def borrar_sub_tarea(sub_id):
    sub_tarea = SubTarea.objects.filter(id=sub_id)
    sub_tarea.delete()
    imprimir_en_pantalla()

def borrar_tarea(id):
    tarea = Tarea.objects.filter(id=id)
    tarea.delete()
    imprimir_en_pantalla() """
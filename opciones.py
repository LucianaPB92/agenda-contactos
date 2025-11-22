import re
from tkinter import messagebox
import sqlite3
from conexionDB import DB_NAME

# ---------- FUNCIONES PRINCIPALES ----------
def validar_contacto(nombre, apellido, celular, email):
    """
    Valida los datos de un contacto antes de ser guardados o modificados.

    Args:
        nombre (str): Nombre del contacto.
        apellido (str): Apellido del contacto.
        celular (str): Número de celular, debe contener solo dígitos.
        email (str): Correo electrónico del contacto en formato válido.

    Returns:
        bool: True si todos los datos son válidos, False en caso contrario.
    """
    nombre = nombre.strip()
    apellido = apellido.strip()
    celular = celular.strip()
    email = email.strip()


    # Validar nombre y apellido solo letras
    if not (nombre and apellido and celular and email):
        messagebox.showwarning("Campos vacíos", "Complete todos los campos.")
        return False
    patron_nombre = r"^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$"
    

    if not re.match(patron_nombre, nombre):
        messagebox.showwarning("Error en nombre", "El nombre solo debe contener letras y espacios.")
        return False

    
    if not re.match(patron_nombre, apellido):
        messagebox.showwarning("Error en apellido", "El apellido solo debe contener letras y espacios.")
        return False

    # Validar celular solo números
    if not celular.isdigit():
        messagebox.showwarning("Error en celular", "El celular solo debe contener números.")
        return False

    # Validar email con formato básico
    patron_email = r"^[^@]+@[^@]+\.[^@]+$"

    if not re.match(patron_email, email):
        messagebox.showwarning("Error en email", "Ingrese un email válido (ejemplo: usuario@dominio.com).")
        return False

    return True

def capitalizar_nombre_apellido(nombre, apellido):
    """
    Aplica capitalización al nombre y apellido (primera letra en mayúscula).

    Args:
        nombre (str): Nombre del contacto.
        apellido (str): Apellido del contacto.

    Returns:
        tuple[str, str]: Nombre y apellido capitalizados.
    """
    nombre = " ".join(nombre.strip().title().split())     
    apellido = " ".join(apellido.strip().title().split()) 
    return nombre, apellido


def agregar_contacto(nombre, apellido, celular, email):

    """
    Inserta un nuevo contacto en la base de datos si los datos son válidos.

    Args:
        nombre (str): Nombre del contacto.
        apellido (str): Apellido del contacto.
        celular (str): Número de celular (solo dígitos).
        email (str): Dirección de correo electrónico válida.

    Returns:
        bool: True si se agregó correctamente, False en caso de error de validación.
    """
    #validacion de campos de contacto
    if not validar_contacto(nombre, apellido, celular, email):
        return False
    
    nombre, apellido = capitalizar_nombre_apellido(nombre, apellido)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO contactos (nombre, apellido, celular, email) VALUES (?, ?, ?, ?)",
                   (nombre, apellido, celular, email))
    conn.commit()
    conn.close()
    return True



def listar_contactos():
    """
    Obtiene todos los contactos de la base de datos.

    Returns:
        list[tuple]: Lista de tuplas con los contactos. Cada tupla contiene:
            (id, nombre, apellido, celular, email).
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, apellido, celular, email FROM contactos")
    resultados = cursor.fetchall()
    conn.close()
    return resultados


def eliminar_contacto(contacto_id):
    """
    Elimina un contacto de la base de datos tras confirmar con el usuario.

    Args:
        contacto_id (int): ID del contacto a eliminar.

    Returns:
        bool: True si se eliminó correctamente, False si se cancela la acción.
    """
    respuesta = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este contacto?")
    if respuesta:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contactos WHERE id = ?", (contacto_id,))
        conn.commit()
        conn.close()
        return True
    return False


def modificar_contacto(contacto_id, nombre, apellido, celular, email):

    """
    Modifica los datos de un contacto existente en la base de datos.

    Args:
        contacto_id (int): ID del contacto a modificar.
        nombre (str): Nuevo nombre del contacto.
        apellido (str): Nuevo apellido del contacto.
        celular (str): Nuevo número de celular.
        email (str): Nuevo correo electrónico.

    Returns:
        bool: True si se actualizó correctamente, False si la validación falla.
    """
    if not validar_contacto(nombre, apellido, celular, email):
        return False
    
    nombre, apellido = capitalizar_nombre_apellido(nombre, apellido)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE contactos
        SET nombre = ?, apellido = ?, celular = ?, email = ?
        WHERE id = ?
    """, (nombre, apellido, celular, email, contacto_id))
    conn.commit()
    conn.close()
    return True
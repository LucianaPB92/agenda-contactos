# Mini Agenda de Contactos

## Descripción
La **Mini Agenda de Contactos** es una aplicación de escritorio desarrollada en Python con **Tkinter** y **SQLite**.  
Nos permite agregar, listar, modificar y eliminar contactos de manera rápida y sencilla.

---

## Características
- Interfaz gráfica con campos para:
  - Nombre
  - Apellido
  - Celular
  - Email
- Validación de datos:
  - Nombres y apellidos solo con letras y espacios.
  - Celular solo números.
  - Formato de email básico.
- Listado de contactos en una tabla (**Listbox**) con selección.
- Funciones de:
  - Agregar contacto
  - Modificar contacto
  - Eliminar contacto
- Soporte de íconos y fuentes personalizadas.
- Guardado de los contactos en **SQLite** (`agenda_contactos.db`).

---

## Requisitos
- Python 3.x
- Módulos:
  - `tkinter`
  - `sqlite3`
  - `re`

---

## Uso paso a paso

### 1. Agregar un contacto
1. Abrir la aplicación ejecutando:
   mi_agenda_app
2. En el panel **Datos del contacto**, completar los campos:
   - **Nombre**
   - **Apellido**
   - **Celular**
   - **Email**
2. Presionar el botón **Agregar contacto**.
4. Aparecerá un mensaje de confirmación y el contacto se agregará al listado.

### 2. Modificar un contacto
1. Seleccionar el contacto deseado en la lista de contactos.
2. Presionar el botón **Cargar seleccionado para modificar**.
3. Los campos del panel **Datos del contacto** se llenarán con los datos del contacto.
4. Modificar la información que se desee cambiar.
5. Presionar el botón **Modificar contacto**.
6. Aparecerá un mensaje de confirmación y el contacto se actualizará en la lista.

### 3. Eliminar un contacto
1. Seleccionar el contacto que se desea eliminar en la lista de contactos.
2. Presionar el botón **Eliminar seleccionado**.
3. Confirmar la eliminación en el cuadro de diálogo.
4. El contacto será eliminado de la base de datos y desaparecerá del listado.

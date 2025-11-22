import tkinter as tk
from tkinter import ttk, messagebox
from opciones import agregar_contacto, listar_contactos, eliminar_contacto, modificar_contacto

def iniciar_gui():
    """
    Inicializa la interfaz gráfica de la mini agenda de contactos.

    Configura la ventana principal de Tkinter, la fuente "Maiandra GD",
    colores, íconos, estilos de widgets y los frames para ingresar datos 
    de contactos y mostrar la lista de contactos.

    Contiene las funciones internas:
    - actualizar_listbox(): Actualiza la lista de contactos desde la base de datos.
    - agregar(): Agrega un nuevo contacto.
    - eliminar(): Elimina el contacto seleccionado.
    - cargar_para_modificar(): Carga un contacto para editarlo.
    - modificar(): Modifica los datos de un contacto existente.
    """
    root = tk.Tk()
    root.title("Mini Agenda de Contactos")
    
    # ---------- Fuente de Windows ----------
    nombre_fuente = "Times New Roman"
    root.option_add("*Font", (nombre_fuente, 10, "italic"))

    # ---------- Color de fondo e ícono ----------
    color_fondo = "#B37DCC"
    root.configure(bg=color_fondo)
    try:
        root.iconbitmap("agenda.ico")
    except Exception as e:
        print(f"No se pudo cargar el ícono: {e}")

    # ---------- Estilos ----------
    style = ttk.Style()
    style.configure("TLabelframe.Label", font=(nombre_fuente, 12, "bold","italic"), foreground="black")
    style.configure("TButton", font=(nombre_fuente, 12, "bold","italic"), background="#FF50D3", foreground="black")
    style.map("TButton",
              background=[("active", "#04F7D7")],
              foreground=[("active", "black")])

    # ---------- Funciones internas ----------
    def actualizar_listbox():
        """Actualiza la lista de contactos desde la base de datos."""
        listbox_contactos.delete(0, tk.END)
        for c in listar_contactos():
            listbox_contactos.insert(tk.END, f"{c[0]} - {c[1]} - {c[2]} - {c[3]} - {c[4]}")

    def agregar():
        """Agrega un nuevo contacto a la base de datos y actualiza la lista."""
        exito = agregar_contacto(entry_nombre.get(), entry_apellido.get(),
                                 entry_celular.get(), entry_email.get())
        if exito:
            entry_nombre.delete(0, tk.END)
            entry_apellido.delete(0, tk.END)
            entry_celular.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Contacto agregado correctamente")
            actualizar_listbox()

    def eliminar():
        """Elimina el contacto seleccionado de la lista y la base de datos."""
        seleccionado = listbox_contactos.curselection()
        if not seleccionado:
            return
        item = listbox_contactos.get(seleccionado)
        contacto_id = item.split(" - ")[0]
        if eliminar_contacto(contacto_id):
            messagebox.showinfo("Éxito", "Contacto eliminado correctamente")
            actualizar_listbox()

    def cargar_para_modificar():
        """Carga los datos del contacto seleccionado en los campos de entrada para modificarlo."""
        seleccionado = listbox_contactos.curselection()
        if not seleccionado:
            return
        item = listbox_contactos.get(seleccionado)
        contacto_id, nombre, apellido, celular, email = item.split(" - ")
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, nombre)
        entry_apellido.delete(0, tk.END)
        entry_apellido.insert(0, apellido)
        entry_celular.delete(0, tk.END)
        entry_celular.insert(0, celular)
        entry_email.delete(0, tk.END)
        entry_email.insert(0, email)
        btn_modificar.config(state=tk.NORMAL)
        btn_agregar.config(state=tk.DISABLED)
        btn_modificar.contacto_id = contacto_id

    def modificar():
        """Modifica los datos del contacto cargado en los campos de entrada."""
        contacto_id = btn_modificar.contacto_id
        exito = modificar_contacto(contacto_id, entry_nombre.get(),
                                   entry_apellido.get(), entry_celular.get(),
                                   entry_email.get())
        if exito:
            entry_nombre.delete(0, tk.END)
            entry_apellido.delete(0, tk.END)
            entry_celular.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            btn_modificar.config(state=tk.DISABLED)
            btn_agregar.config(state=tk.NORMAL)
            actualizar_listbox()
            messagebox.showinfo("Éxito", "Contacto actualizado correctamente")

    # ---------- Frame para datos de contacto ----------
    datos_frame = ttk.LabelFrame(root, text="Datos del contacto")
    datos_frame.pack(padx=20, pady=20, fill="x")
    style.configure("Datos.TLabelframe", background="#EC76B7")
    datos_frame.configure(style="Datos.TLabelframe")

    ttk.Label(datos_frame, text="Nombre", width=10, anchor="w").grid(row=0, column=0, padx=8, pady=8)
    entry_nombre = ttk.Entry(datos_frame)
    entry_nombre.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

    ttk.Label(datos_frame, text="Apellido", width=10, anchor="w").grid(row=1, column=0, padx=8, pady=8)
    entry_apellido = ttk.Entry(datos_frame)
    entry_apellido.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

    ttk.Label(datos_frame, text="Celular", width=10, anchor="w").grid(row=2, column=0, padx=8, pady=8)
    entry_celular = ttk.Entry(datos_frame)
    entry_celular.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

    ttk.Label(datos_frame, text="Email", width=10, anchor="w").grid(row=3, column=0, padx=8, pady=8)
    entry_email = ttk.Entry(datos_frame)
    entry_email.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

    btn_agregar = ttk.Button(datos_frame, text="Agregar contacto", command=agregar, style="TButton")
    btn_agregar.grid(row=4, column=0, columnspan=2, pady=10)
    datos_frame.columnconfigure(1, weight=1)

    # ---------- Frame para lista de contactos ----------
    lista_frame = ttk.LabelFrame(root, text="Lista de contactos")
    lista_frame.pack(padx=10, pady=10, fill="both", expand=True)
    style.configure("Lista.TLabelframe", background="#DDC1E4")
    lista_frame.configure(style="Lista.TLabelframe")

    listbox_contactos = tk.Listbox(lista_frame, bg="#EDEAEE", fg="black", font=(nombre_fuente, 12, "italic"))
    listbox_contactos.pack(padx=10, pady=8, fill="both", expand=True)
    listbox_contactos.config(selectbackground="#EB90E3", selectforeground="black")

    botones_frame = ttk.Frame(lista_frame)
    botones_frame.pack(pady=10)

    btn_cargar = ttk.Button(botones_frame, text="Cargar seleccionado para modificar",
                            command=cargar_para_modificar, style="TButton")
    btn_cargar.pack(side="left", padx=5)

    btn_modificar = ttk.Button(botones_frame, text="Modificar contacto",
                               command=modificar, state=tk.DISABLED, style="TButton")
    btn_modificar.pack(side="left", padx=5)

    btn_eliminar = ttk.Button(botones_frame, text="Eliminar seleccionado",
                              command=eliminar, style="TButton")
    btn_eliminar.pack(side="left", padx=5)

    actualizar_listbox()
    root.mainloop()

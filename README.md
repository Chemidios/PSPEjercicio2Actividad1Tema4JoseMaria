# Enviar correos a Mailtrap con Tkinter

Este proyecto contiene un programa en Python (`mailtrap_sender.py`) que permite enviar correos HTML a un servidor SMTP (ej. Mailtrap) usando una interfaz gráfica Tkinter.

Características importantes:
- No se usa STARTTLS (tal como se pide). Si desea cifrado, active "Usar SSL" y use puerto 465.
- Panel izquierdo: editor HTML
- Panel derecho: logs y respuestas del servidor SMTP

Requisitos:
- Python 3.8+ (utiliza solo librerías de la stdlib)

Ejecutar:
```bash
python mailtrap_sender.py
```

Pasos para comprobar con Mailtrap:
1. Crear una cuenta gratuita en https://mailtrap.io y abrir una bandeja (Inbox > Sandbox).
2. En la bandeja, haga clic en "SMTP settings" y copie Host, Port, Username y Password.
3. Rellene los campos correspondientes en la aplicación y pulse "Enviar".
4. Tome dos pantallazos: (A) la aplicación indicando que el mensaje se ha enviado y (B) el Inbox-Sandbox de Mailtrap mostrando el mensaje recibido.
5. Pegue ambas capturas en el mismo documento que usó en el Ejercicio1 y suba todo a su repositorio de GitHub.

Notas para la entrega:
- No incluya credenciales en el repositorio.
- Incluya en el repo el código y el documento con las capturas de pantalla.

Contacto: profesor / guía de la asignatura.

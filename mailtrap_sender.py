"""
Programa: mailtrap_sender.py
Descripción: GUI en Tkinter para enviar correos HTML a un servidor SMTP (ej. Mailtrap).
- No incluye STARTTLS
- Permite SSL (puerto 465) o conexión sin TLS (ej. 2525)
- Panel izquierdo: editor HTML
- Panel derecho: logs / respuestas del servidor

Instrucciones rápidas:
1. Crea una cuenta gratuita en Mailtrap (https://mailtrap.io) y copia las credenciales SMTP (host, puerto, username, password).
2. Ejecuta este script: python mailtrap_sender.py
3. Rellena los datos de conexión y el mensaje HTML y pulsa "Enviar".
4. Guarda capturas de pantalla: (a) app indicando "Mensaje enviado" y (b) Inbox-Sandbox de Mailtrap con el mensaje recibido.

Autor: Material docente - Ejercicio 2
"""

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import io
import contextlib
from datetime import datetime


class MailtrapSenderApp:
    def __init__(self, root):
        self.root = root
        root.title("Mailtrap SMTP Sender")
        root.geometry("1000x600")

        # --- Connection frame ---
        conn_frame = ttk.LabelFrame(root, text="Conexión SMTP")
        conn_frame.pack(fill="x", padx=8, pady=6)

        labels = ["Host", "Puerto", "Usuario (username)", "Contraseña (password)", "From", "To (coma separados)", "Asunto"]
        self.entries = {}
        for i, lab in enumerate(labels):
            lbl = ttk.Label(conn_frame, text=lab)
            lbl.grid(row=0, column=i * 2, sticky="w", padx=4, pady=4)
            ent = ttk.Entry(conn_frame, width=18, show="*" if "Contraseña" in lab else None)
            ent.grid(row=0, column=i * 2 + 1, sticky="w", padx=4, pady=4)
            self.entries[lab] = ent

        # Set sensible defaults
        self.entries["Host"].insert(0, "smtp.mailtrap.io")
        self.entries["Puerto"].insert(0, "2525")

        # SSL checkbox
        self.use_ssl = tk.BooleanVar(value=False)
        ssl_cb = ttk.Checkbutton(conn_frame, text="Usar SSL (puerto 465)", variable=self.use_ssl)
        ssl_cb.grid(row=1, column=0, columnspan=2, sticky="w", padx=4, pady=4)

        # Buttons
        btn_frame = ttk.Frame(conn_frame)
        btn_frame.grid(row=1, column=2, columnspan=10, sticky="e")
        send_btn = ttk.Button(btn_frame, text="Enviar", command=self.on_send)
        send_btn.pack(side="left", padx=6)
        clear_btn = ttk.Button(btn_frame, text="Borrar logs", command=self.clear_logs)
        clear_btn.pack(side="left", padx=6)
        sample_btn = ttk.Button(btn_frame, text="Rellenar ejemplo", command=self.fill_sample)
        sample_btn.pack(side="left", padx=6)

        # --- Main panels: left (HTML), right (logs) ---
        main_pane = ttk.PanedWindow(root, orient=tk.HORIZONTAL)
        main_pane.pack(fill="both", expand=True, padx=8, pady=6)

        left_frame = ttk.Frame(main_pane)
        right_frame = ttk.Frame(main_pane, width=350)
        main_pane.add(left_frame, weight=3)
        main_pane.add(right_frame, weight=1)

        # HTML editor
        ttk.Label(left_frame, text="Editor HTML (mensaje):").pack(anchor="w")
        self.html_text = ScrolledText(left_frame, wrap=tk.WORD)
        self.html_text.pack(fill="both", expand=True)
        self.html_text.insert("1.0", "<h1>Hola Mailtrap</h1><p>Mensaje de prueba enviado desde la práctica.</p>")

        # Logs / responses
        ttk.Label(right_frame, text="Logs / respuestas SMTP:").pack(anchor="w")
        self.log_text = ScrolledText(right_frame, wrap=tk.WORD, state="disabled", width=40)
        self.log_text.pack(fill="both", expand=True)

        # Footer
        footer = ttk.Frame(root)
        footer.pack(fill="x", padx=8, pady=4)
        ttk.Label(footer, text="Nota: No se usa STARTTLS. Si desea TLS, marque 'Usar SSL' y pruebe con el puerto 465.").pack(side="left")

    def log(self, message: str):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.log_text.configure(state="normal")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.configure(state="disabled")

    def clear_logs(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", tk.END)
        self.log_text.configure(state="disabled")

    def fill_sample(self):
        # Example placeholders to help students
        self.entries["From"].delete(0, tk.END)
        self.entries["From"].insert(0, "from@example.com")
        self.entries["To (coma separados)"].delete(0, tk.END)
        self.entries["To (coma separados)"].insert(0, "to@example.com")
        self.entries["Asunto"].delete(0, tk.END)
        self.entries["Asunto"].insert(0, "Prueba Mailtrap - PSP")
        self.log("Campos rellenados con ejemplo. No son credenciales reales: sustituir por sus datos de Mailtrap.")

    def on_send(self):
        host = self.entries["Host"].get().strip()
        port_text = self.entries["Puerto"].get().strip()
        user = self.entries["Usuario (username)"].get().strip()
        password = self.entries["Contraseña (password)"].get().strip()
        from_addr = self.entries["From"].get().strip()
        to_addrs = self.entries["To (coma separados)"].get().strip()
        subject = self.entries["Asunto"].get().strip()
        html_body = self.html_text.get("1.0", tk.END).strip()

        if not (host and port_text and user and password and from_addr and to_addrs):
            messagebox.showwarning("Faltan datos", "Rellene Host, Puerto, Usuario, Contraseña, From y To antes de enviar.")
            return

        try:
            port = int(port_text)
        except ValueError:
            messagebox.showerror("Puerto inválido", "El puerto debe ser un número entero.")
            return

        # Build message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = from_addr
        msg['To'] = to_addrs
        msg.attach(MIMEText(html_body, 'html'))

        # Attempt to connect and send
        self.log(f"Intentando conectar a {host}:{port}  (SSL={self.use_ssl.get()})")
        try:
            # Capture smtplib debug output into buffer
            debug_buf = io.StringIO()
            with contextlib.redirect_stdout(debug_buf):
                if self.use_ssl.get():
                    smtp = smtplib.SMTP_SSL(host, port, timeout=15)
                else:
                    smtp = smtplib.SMTP(host, port, timeout=15)
                smtp.set_debuglevel(1)

                smtp.login(user, password)
                self.log("Autenticación satisfactoria.")

                # sendmail returns dict of refused recipients
                refused = smtp.sendmail(from_addr, [addr.strip() for addr in to_addrs.split(',') if addr.strip()], msg.as_string())

                smtp.quit()

            debug_output = debug_buf.getvalue()
            if debug_output:
                self.log("Salida debug SMTP:\n" + debug_output)

            if refused:
                self.log(f"Algunos destinatarios fueron rechazados: {refused}")
                messagebox.showwarning("Envío parcial", "El servidor rechazó a algunos destinatarios. Revise los logs.")
            else:
                self.log("Mensaje enviado correctamente.")
                messagebox.showinfo("Éxito", "Mensaje enviado correctamente. Compruebe su bandeja (Inbox) en Mailtrap.")

        except Exception as e:
            self.log(f"ERROR: {type(e).__name__}: {e}")
            messagebox.showerror("Error al enviar", f"Se produjo un error: {e}")


def main():
    root = tk.Tk()
    app = MailtrapSenderApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()

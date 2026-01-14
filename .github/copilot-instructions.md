# copilot-instructions for this repository

## Goal
This project provides a small Tkinter app (`mailtrap_sender.py`) used to compose and send HTML emails to an SMTP server (Mailtrap is the intended test target). The app intentionally does **not** use STARTTLS. The purpose of these instructions is to help an AI coding agent become productive quickly on tasks like bug fixes, small feature additions (attachments, logging), or test scaffolding.

## Quick runtime facts
- Run: `python mailtrap_sender.py` (Python 3.8+; no external packages required).
- Default host/port in the UI: `smtp.mailtrap.io:2525`. SSL option exists for port 465 (no STARTTLS anywhere in code).
- Compose HTML on the left panel; server responses and debug are printed (read-only) on the right panel.

## Important files
- `mailtrap_sender.py` — single-window Tkinter GUI + SMTP send logic. Look here for connection/GUI flow and where logs are produced.
- `README.md` — short user instructions for running and for Mailtrap verification.
- `ENTREGABLE.md` — instructions students will follow to prepare screenshots and upload.

## Project-specific conventions & patterns
- No STARTTLS usage: the UI exposes a boolean `Usar SSL (puerto 465)` and the code uses `smtplib.SMTP_SSL` when selected; otherwise it connects with plain `smtplib.SMTP` and no `starttls()` call.
- SMTP debug output is captured by redirecting stdout into an in-memory buffer and then appended to the right-hand logs panel. Search for `contextlib.redirect_stdout` to see the capture point.
- The app expects the user to enter credentials manually in the UI; **credentials must not be committed**. The repo `.gitignore` already excludes common sensitive files.

## How to interpret logs and failures
- Successful send: log shows `Autenticación satisfactoria.` followed by `Mensaje enviado correctamente.` and a GUI confirmation dialog.
- Refused recipients: `sendmail` returns a `dict` of refused recipients — code logs that and shows a warning.
- Network/auth errors: exceptions are caught and fully logged (`ERROR: <exception>`). Typical causes: wrong username/password, bad port, firewall blocking outbound SMTP.

## Where to change behavior (code pointers)
- To change debug capture: modify the block where `contextlib.redirect_stdout(debug_buf)` is used in `on_send()`.
- To add attachments: modify the MIME construction in `on_send()` (currently uses `MIMEText(..., 'html')` inside a `MIMEMultipart('alternative')`). See Python `email` docs for `MIMEBase` usage.
- To add unit tests: isolate sending logic into a helper function and mock `smtplib.SMTP` / `smtplib.SMTP_SSL` to exercise error branches.

## Typical tasks an agent can perform (examples)
- Fix a bug where SMTP exceptions are swallowed -> make sure all exceptions include tracebacks in logs.
- Add support for file attachments and update the GUI with a file picker.
- Add a "Save draft" feature that saves the HTML to a file.
- Add CLI mode for automated sending (non-GUI) for use in CI or scripting.

## Testing & validation steps (manual)
1. Create a Mailtrap free account and get SMTP credentials (Host, Port, Username, Password).
2. Run the app, fill credentials, and send one message (HTML body) to your inbox.
3. Verify logs show authentication + success, and confirm the message appears in Mailtrap Inbox-Sandbox.

## Security / secrets
- Do not hardcode or commit SMTP credentials. Prefer manual entry in the UI or a runtime-only `.env` file (not committed).

If anything in these instructions is unclear or you want me to expand any section (e.g., add a unit-test scaffold or implement attachments), tell me which one and I will update the instructions and/or implement the change directly.
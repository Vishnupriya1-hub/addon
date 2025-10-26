import smtplib
def sent_mail(message.id):
    with smtplib.SMTP('smtp.gmail.com', 587)as smtp:
        smtp.ehlo()
        smtp.login('priyavishnupriya556@gmail.com','16/11/2025')
        smtp.ehlo()

        smtp.sendemail(message,id,)






















# email with python


# import smtplib

# from email.message import EmailMessage


# with open(textfile) as fp:
#     msg = EmailMessage()
#     msg.set_content(fp.read())
# msg['Subject'] = f'The contents of {textfile}'
# msg['From'] = me
# msg['To'] = you


# s = smtplib.SMTP('localhost')
# s.send_message(msg)
# s.quit()





# import smtplib
# from email.message import EmailMessage


# textfile = "message.txt"
# me = "your_email@gmail.com"
# you = "recipient@example.com"
# app_password = "your_app_password"

# # Create the email
# msg = EmailMessage()
# with open(textfile,'r' ) as fp:
#     msg.set_content(fp.read())


# msg['Subject'] = f'The contents of {textfile}'
# msg['From'] = me
# msg['To'] = you

# # Send email using Gmail's SMTP server
# with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
#     smtp.login(me, app_password)
#     smtp.send_message(msg)

# print("Email sent successfully.")





# import smtplib
# from email.message import EmailMessage

# # Replace with your actual Gmail address
# me = "your_email@gmail.com"

# # Use your generated app password here
# app_password = "abcd efgh ijkl mnop"  # 16-character app password (no spaces if passed in string)

# msg = EmailMessage()
# msg.set_content("Hello from Python!")
# msg['Subject'] = "Test Email"
# msg['From'] = me
# msg['To'] = "recipient@example.com"

# with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
#     smtp.login(me, app_password)
#     smtp.send_message(msg)     







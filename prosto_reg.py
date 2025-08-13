import tkinter as tk
from tkinter import messagebox
import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def generate_random_key(length=12):
    characters = string.ascii_letters + string.digits
    random_key = ''.join(random.choice(characters) for _ in range(length))
    return random_key

def send_email(email, key):
    smtp_server = 'smtp.gmail.com'
    smtp_port = 587

    sender_email = 'nescamproject@gmail.com'
    sender_password = 'vfqy vike zbzt mdng'
    subject = 'Регистрация в программе.'
    body = f'Для завершения регистрации введите следующий ключ:\n{key}'

    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = email
    message['Subject'] = subject
    message.attach(MIMEText(body, 'plain', 'utf-8'))

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, email, message.as_string())
        server.quit()
    except Exception as e:
        messagebox.showerror('Ошибка', f'Ошибка при отправке письма: {e}')
        return False

    return True

def register():
    email = email_entry.get()
    password = password_entry.get()

    if email.strip() == '' or password.strip() == '':
        messagebox.showerror('Ошибка', 'Заполните все поля!')
    else:
        registration_key = generate_random_key()
        if send_email(email, registration_key):
            messagebox.showinfo('Успех', 'Ключ для завершения регистрации отправлен на вашу почту.')
            code_label = tk.Label(window, text='Code:')
            code_label.pack()
            code_entry = tk.Entry(window)
            code_entry.pack()
            def register_with_code():
                user_code = code_entry.get()
                if user_code == registration_key:
                    messagebox.showinfo('Успех', 'Регистрация успешна!')
                else:
                    messagebox.showerror('Ошибка', 'Неверный код!')
            register_button.config(text='Подтвердить', command=register_with_code)
        else:
            messagebox.showerror('Ошибка', 'Произошла ошибка при отправке ключа.')

window = tk.Tk()
window.title('Регистрация')
window.geometry('300x200')

email_label = tk.Label(window, text='E-mail:')
email_label.pack()
email_entry = tk.Entry(window)
email_entry.pack()

password_label = tk.Label(window, text='Пароль:')
password_label.pack()
password_entry = tk.Entry(window, show='*')
password_entry.pack()

register_button = tk.Button(window, text='Зарегистрироваться', command=register)
register_button.pack()

window.mainloop()

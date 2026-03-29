import email
import imaplib
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


class EmailClient:
    """Класс для работы с электронной почтой."""

    # Все значения определяются в конструкторе (согласно заданию)
    def __init__(self, login, password, smtp_server="smtp.gmail.com", imap_server="imap.gmail.com"):
        self.login = login
        self.password = password
        self.smtp_server = smtp_server
        self.imap_server = imap_server

    def send_message(self, recipients: list, subject: str, message: str) -> None:
        """Метод для отправки писем."""
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))

        # Безопасное подключение через with
        with smtplib.SMTP(self.smtp_server, 587) as ms:
            ms.ehlo()
            ms.starttls()
            ms.ehlo()
            ms.login(self.login, self.password)
            # Исправлена логическая ошибка из старого кода
            ms.sendmail(self.login, recipients, msg.as_string())

    def receive_latest_message(self, header: str = None):
        """Метод для получения последнего письма."""
        with imaplib.IMAP4_SSL(self.imap_server) as mail:
            mail.login(self.login, self.password)
            mail.select("inbox")

            criterion = f'(HEADER Subject "{header}")' if header else 'ALL'
            result, data = mail.uid('search', None, criterion)

            assert data[0], 'Нет писем с указанным заголовком'

            latest_email_uid = data[0].split()[-1]
            result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')

            raw_email = data[0][1]

            if isinstance(raw_email, bytes):
                return email.message_from_bytes(raw_email)
            return email.message_from_string(raw_email)


if __name__ == '__main__':
    # Пример вызова
    print(
        "Класс EmailClient успешно инициализирован. Закомментируйте методы отправки/получения, так как нужны реальные логин и пароль.")

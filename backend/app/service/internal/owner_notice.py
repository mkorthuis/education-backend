"""Short emails to the site's owner about the site itself, never about a visitor or what they asked."""
import logging
import smtplib
import ssl
import threading
from email.message import EmailMessage

from app.core.config import settings

logger = logging.getLogger(__name__)

TIMEOUT = 15


def send_soon(subject: str, text: str) -> None:
    """Sends a notice without holding up whoever is waiting for an answer."""
    threading.Thread(target=send, args=(subject, text), daemon=True).start()


def send(subject: str, text: str) -> bool:
    """Whether the notice was emailed. It's always in the log, where it stays if it couldn't be."""
    logger.warning("Notice to the owner: %s", subject)
    if not (settings.NOTICE_TO and settings.NOTICE_SMTP_HOST and settings.NOTICE_SMTP_USER and settings.NOTICE_SMTP_PASSWORD):
        return False
    message = EmailMessage()
    message["Subject"] = f"NH Education Facts: {subject}"
    message["From"] = settings.NOTICE_SMTP_USER
    message["To"] = settings.NOTICE_TO
    message.set_content(text)
    try:
        with smtplib.SMTP(settings.NOTICE_SMTP_HOST, settings.NOTICE_SMTP_PORT, timeout=TIMEOUT) as server:
            server.starttls(context=ssl.create_default_context())
            server.login(settings.NOTICE_SMTP_USER, settings.NOTICE_SMTP_PASSWORD)
            server.send_message(message)
        return True
    except (smtplib.SMTPException, OSError) as error:
        logger.error("Couldn't email the notice: %s", type(error).__name__)
        return False

import resend
from core.config import settings

resend.api_key = settings.resend_api_key


def send_appointment_confirmation(
    to_email: str,
    patient_name: str,
    appointment_details: dict,
) -> bool:
    try:
        resend.Emails.send({
            "from": settings.resend_from_email,
            "to": to_email,
            "subject": "Appointment Confirmed",
            "html": f"""
                <h2>Appointment Confirmed</h2>
                <p>Hi {patient_name},</p>
                <p>Your appointment has been confirmed.</p>
                <ul>
                    <li><strong>Date:</strong> {appointment_details.get('scheduled_at', 'TBD')}</li>
                    <li><strong>Service:</strong> {appointment_details.get('service', 'General Consultation')}</li>
                </ul>
                <p>Thank you for choosing us.</p>
            """,
        })
        return True
    except Exception:
        return False


def send_appointment_status_update(
    to_email: str,
    patient_name: str,
    status: str,
    appointment_details: dict,
) -> bool:
    try:
        resend.Emails.send({
            "from": settings.resend_from_email,
            "to": to_email,
            "subject": f"Appointment {status.capitalize()}",
            "html": f"""
                <h2>Appointment {status.capitalize()}</h2>
                <p>Hi {patient_name},</p>
                <p>Your appointment status has been updated to: <strong>{status}</strong>.</p>
                <ul>
                    <li><strong>Date:</strong> {appointment_details.get('scheduled_at', 'TBD')}</li>
                </ul>
            """,
        })
        return True
    except Exception:
        return False

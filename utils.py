import os
from flask_mail import Message
from app import mail, app

ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_file_size(file_path):
    """Get file size in bytes"""
    try:
        return os.path.getsize(file_path)
    except OSError:
        return 0

def format_file_size(size_bytes):
    """Convert bytes to human readable format"""
    if size_bytes == 0:
        return "0B"
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    return f"{size_bytes:.1f}{size_names[i]}"

def send_email(to_email, subject, body):
    """Send email notification"""
    try:
        sender = app.config.get('MAIL_DEFAULT_SENDER') or 'noreply@edunotes.com'
        msg = Message(
            subject=subject,
            recipients=[to_email],
            body=body,
            sender=sender
        )
        mail.send(msg)
        return True
    except Exception as e:
        app.logger.error(f"Failed to send email to {to_email}: {e}")
        return False

def get_semester_options():
    """Get list of semester options"""
    return [
        (1, "Semester 1"),
        (2, "Semester 2"), 
        (3, "Semester 3"),
        (4, "Semester 4"),
        (5, "Semester 5"),
        (6, "Semester 6"),
        (7, "Semester 7"),
        (8, "Semester 8")
    ]

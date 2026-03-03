import yagmail

def send_email(to_email, mentor, date):

    yag = yagmail.SMTP(
        user="your_email@gmail.com",
        password="app_password"
    )

    subject = "EduMate Appointment Confirmation"

    body = f"""
    Your session with {mentor} is booked for {date}.

    Thanks,
    EduMate Team
    """

    yag.send(to=to_email, subject=subject, contents=body)

from email.message import EmailMessage

from pydantic import EmailStr

from app.config import settings


def create_booking_confirmation_template(
        booking: dict,
        email_to: EmailStr,
        payment_url: str,
):
    email = EmailMessage()

    email[
        'Subject'] = (f"Complete your booking for "
                      f"{booking.get('room_name', 'your room')}")
    email['From'] = settings.SMTP_USER
    email['To'] = email_to

    email.set_content(
        f'''
                <div style='font-family: Arial, sans-serif; line-height: 1.6; color: 
                #333; max-width: 600px; margin: 0 auto; border: 1px solid #ddd; 
                padding: 20px; border-radius: 8px;'>
                    <h2 style='color: #2e6c80; text-align: center;'>Action Required: 
                    Complete your payment ⏳</h2>
                    <p>Hello,</p>
                    <p>We have successfully received your booking request. To secure 
                    your reservation, please complete the payment within the next 
                    <strong>35 minutes</strong>.</p>

                    <div style='background-color: #f9f9f9; padding: 15px; 
                    border-radius: 5px; margin: 20px 0;'>
                        <h3 style='margin-top: 0; color: #2e6c80;'>Booking Details:</h3>
                        <ul style='list-style-type: none; padding: 0;'>
                            <li style='margin-bottom: 10px;'><strong>Room:</strong> 
{booking.get('room_name', 'Standard Room')}</li>
                            <li style='margin-bottom: 
                            10px;'><strong>Check-in:</strong> 
{booking.get('date_from', '')}</li>
                            <li style='margin-bottom: 
                            10px;'><strong>Check-out:</strong> 
{booking.get('date_to', '')}</li>
                            <li style='margin-bottom: 
                            10px;'><strong>Duration:</strong> 
{booking.get('total_days', '?')} night(s)</li>
                            <hr style='border: 0; border-top: 1px solid #ddd; margin: 
                            15px 0;'>
                            <li style='font-size: 18px;'><strong>Total 
                            Price:</strong> ${booking.get('total_cost', '0.00')}</li>
                        </ul>
                    </div>

                    <div style='text-align: center; margin-top: 30px;'>
                        <a href='{payment_url}' style='background-color: #2e6c80; 
                        color: white; padding: 12px 25px; text-decoration: none; 
                        border-radius: 5px; font-weight: bold; display: inline-block;'>
                            Pay Now Securely
                        </a>
                    </div>

                    <p style='color: #d9534f; font-size: 13px; margin-top: 30px; 
                    text-align: center;'>
                        <em>Note: If you do not complete the payment within 35 
                        minutes, this booking will be automatically cancelled.</em>
                    </p>
                </div>
            ''',
        subtype='html'
    )
    return email


def create_success_payment_template(
        booking: dict,
        email_to: EmailStr,
):
    email = EmailMessage()

    email['Subject'] = 'Booking successfully paid ✅'
    email['From'] = settings.SMTP_USER
    email['To'] = email_to

    email.set_content(
        f'''
            <div style='font-family: Arial, sans-serif; line-height: 1.6; color: 
            #333; max-width: 600px; margin: 0 auto; border: 1px solid #ddd; padding: 
            20px; border-radius: 8px;'>
                <h2 style='color: #2e6c80; text-align: center;'>Your booking is 
                confirmed! 🎉</h2>
                <p>Hello,</p>
                <p>Thank you for your payment. We look forward to hosting you.</p>

                <div style='background-color: #f9f9f9; padding: 15px; border-radius: 
                5px; margin: 20px 0;'>
                    <h3 style='margin-top: 0; color: #2e6c80;'>Booking Details:</h3>
                    <ul style='list-style-type: none; padding: 0;'>
                        <li style='margin-bottom: 10px;'><strong>Booking ID:</strong> 
{booking.get('booking_id', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Room 
                        Category:</strong> {booking.get('room_name', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Dates:</strong> 
{booking.get('date_from', '')} to {booking.get('date_to', '')}</li>
                        <li style='margin-bottom: 10px;'><strong>Duration:</strong> 
{booking.get('total_days', '')} nights</li>
                        <hr style='border: 0; border-top: 1px solid #ddd; margin: 
                        15px 0;'>
                        <li style='font-size: 18px;'><strong>Total Paid:</strong> $
{booking.get('total_cost', '0.00')}</li>
                    </ul>
                </div>

                <p style='color: #777; font-size: 13px; margin-top: 30px; text-align: 
                center;'>
                    <em>Note: You can cancel your booking up to 2 days before 
                    arrival.</em>
                </p>
            </div>
        ''',
        subtype='html'
    )
    return email


def create_cancel_payment_template(
        booking: dict,
        email_to: EmailStr,
):
    email = EmailMessage()

    email['Subject'] = 'Booking expired: Payment not received'
    email['From'] = settings.SMTP_USER
    email['To'] = email_to

    email.set_content(
        f'''
            <div style='font-family: Arial, sans-serif; line-height: 1.6; color: 
            #333; max-width: 600px; margin: 0 auto; border: 1px solid #ddd; padding: 
            20px; border-radius: 8px;'>
                <h2 style='color: #d9534f; text-align: center;'>Booking Cancelled ❌</h2>
                <p>Hello,</p>
                <p>Unfortunately, we haven't received your payment in time, so your 
                booking has been automatically cancelled.</p>

                <div style='background-color: #f9f9f9; padding: 15px; border-radius: 
                5px; margin: 20px 0;'>
                    <h3 style='margin-top: 0; color: #d9534f;'>Cancelled Booking 
                    Details:</h3>
                    <ul style='list-style-type: none; padding: 0;'>
                        <li style='margin-bottom: 10px;'><strong>Booking ID:</strong> 
{booking.get('booking_id', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Room 
                        Category:</strong> {booking.get('room_name', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Dates:</strong> 
{booking.get('date_from', '')} to {booking.get('date_to', '')}</li>
                    </ul>
                </div>

                <p style='margin-top: 20px; text-align: center;'>
                    If you still want to book this room, please visit our website and 
                    start a new reservation.
                </p>
            </div>
        ''',
        subtype='html'
    )
    return email


def create_user_cancel_template(
        booking: dict,
        email_to: EmailStr,
):
    email = EmailMessage()

    email['Subject'] = 'Booking Cancellation Confirmation'
    email['From'] = settings.SMTP_USER
    email['To'] = email_to

    email.set_content(
        f'''
            <div style='font-family: Arial, sans-serif; line-height: 1.6; color: 
            #333; max-width: 600px; margin: 0 auto; border: 1px solid #ddd; padding: 
            20px; border-radius: 8px;'>
                <h2 style='color: #2e6c80; text-align: center;'>Cancellation 
                Confirmed</h2>
                <p>Hello,</p>
                <p>We have successfully processed your cancellation request for the 
                following booking:</p>

                <div style='background-color: #f9f9f9; padding: 15px; border-radius: 
                5px; margin: 20px 0;'>
                    <h3 style='margin-top: 0; color: #2e6c80;'>Booking Details:</h3>
                    <ul style='list-style-type: none; padding: 0;'>
                        <li style='margin-bottom: 10px;'><strong>Booking ID:</strong> 
{booking.get('booking_id', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Room 
                        Category:</strong> {booking.get('room_name', 'N/A')}</li>
                        <li style='margin-bottom: 10px;'><strong>Dates:</strong> 
{booking.get('date_from', '')} to {booking.get('date_to', '')}</li>
                    </ul>
                </div>

                <p style='margin-top: 20px; font-size: 14px; text-align: center;'>
                    If you are eligible for a refund according to our policy, 
                    it will be automatically processed to your original payment 
                    method. Please allow a few business days for the funds to appear.
                </p>
                <p style='color: #777; font-size: 13px; text-align: center;'>
                    If you have any questions, please contact our support team.
                </p>
            </div>
        ''',
        subtype='html'
    )
    return email

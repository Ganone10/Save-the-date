import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

# Email configuration
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SENDER_EMAIL = 'alexis.andreani@gmail.com'
SENDER_PASSWORD = 'ilzd ikrr szfe bgml'

# Guest email list
recipients = ['alaraddileklen@gmail.com']
# Load HTML content
with open('Save the date_turk.html', 'r',encoding='utf-8') as f:
    html_content = f.read()

# Load image and set CID
with open('Alara_and_Alexis.PNG', 'rb') as img_file:
    img_data = img_file.read()

# Send to each guest
for recipient in recipients:
    msg = MIMEMultipart('related')
    msg['Subject'] = 'Alara & Alexis'
    msg['From'] = SENDER_EMAIL
    msg['To'] = recipient

    # Attach HTML part with reference to image CID
    msg_alt = MIMEMultipart('alternative')
    msg.attach(msg_alt)

    # Replace image reference in HTML (assumes <img src="cid:photo1"> in HTML)
    html_with_cid = html_content.replace('Alara_and_Alexis.PNG', 'cid:photo1')
    msg_alt.attach(MIMEText(html_with_cid, 'html'))

    # Attach image
    img = MIMEImage(img_data)
    img.add_header('Content-ID', '<photo1>')
    msg.attach(img)

    # Send email
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, recipient, msg.as_string())

    print(f"Sent to {recipient}")

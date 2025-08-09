import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

# Email configuration
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

#SENDER_EMAIL = 'alexis.andreani@gmail.com'
SENDER_EMAIL = 'alexisalarawedding@gmail.com'
#SENDER_PASSWORD = 'ilzd ikrr szfe bgml' #pwd perso
SENDER_PASSWORD = 'elfu wtoo ktzl mzhk'

# Guest email list
recipients_french = ['maximjoly10@gmail.com']
#recipients_turk = ['angerdileklen@gmail.com','abdileklen@hotmail.com','abdileklen@hotmail.com','bicakcituana@gmail.com','pelinsuarslan@gmail.com','acakilciyan@gmail.com','mina.oztekin@gmail.com','sanemcerit98@gmail.com','elifkesikbas@gmail.com','nehir.koca98@gmail.com','serap@yilsertekstil.com','bicakcigulgun@gmail.com','ercanbicakci@yahoo.com','yankierkan@gmail.com','Sedakurtar@yahoo.com','Muerkan@yahoo.com','mertkaraydin@gmail.com']
#recipients_english = ['pedroalmeida@outlook.pt','ahmed.shamekh@yahoo.com','e.dolci@myyahoo.com','albert.dolghiu@gmail.com']


#recipients_french = ['alexis.andreani@gmail.com']
#recipients_turk = ['alaraddileklen@gmail.com']
#recipients_english = ['alexisalarawedding@gmail.com']

# Load HTML turk version ontent
#with open('Save the date_turk.html', 'r',encoding='utf-8') as f:
#    html_content_turk = f.read()

# Load HTML french version content
with open('Save the date_french.html', 'r',encoding='utf-8') as f:
    html_content_french = f.read()


# Load HTML english version content
#with open('Save the date.html', 'r',encoding='utf-8') as f:
#    html_content_english = f.read()

# Load image and set CID
with open('Alara_and_Alexis.PNG', 'rb') as img_file:
    img_data = img_file.read()

# Send to each guest
for recipient in recipients_french:
    msg = MIMEMultipart('related')
    msg['Subject'] = 'Alara & Alexis'
    msg['From'] = SENDER_EMAIL
    msg['To'] = recipient

    # Attach HTML part with reference to image CID
    msg_alt = MIMEMultipart('alternative')
    msg.attach(msg_alt)

    # Replace image reference in HTML (assumes <img src="cid:photo1"> in HTML)
    html_with_cid = html_content_french.replace('Alara_and_Alexis.PNG', 'cid:photo1')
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

# Send to each turkish guest
#for recipient in recipients_turk:
#    msg = MIMEMultipart('related')
#    msg['Subject'] = 'Alara & Alexis'
#    msg['From'] = SENDER_EMAIL
#    msg['To'] = recipient

    # Attach HTML part with reference to image CID
#    msg_alt = MIMEMultipart('alternative')
#    msg.attach(msg_alt)

    # Replace image reference in HTML (assumes <img src="cid:photo1"> in HTML)
#    html_with_cid = html_content_turk.replace('Alara_and_Alexis.PNG', 'cid:photo1')
#    msg_alt.attach(MIMEText(html_with_cid, 'html'))

    # Attach image
#    img = MIMEImage(img_data)
#    img.add_header('Content-ID', '<photo1>')
#    msg.attach(img)

    # Send email
#    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
#        server.starttls()
#        server.login(SENDER_EMAIL, SENDER_PASSWORD)
#        server.sendmail(SENDER_EMAIL, recipient, msg.as_string())

#    print(f"Sent to {recipient}")

# Send to each english guest
#for recipient in recipients_english:
#    msg = MIMEMultipart('related')
#    msg['Subject'] = 'Alara & Alexis'
#    msg['From'] = SENDER_EMAIL
#    msg['To'] = recipient

    # Attach HTML part with reference to image CID
#    msg_alt = MIMEMultipart('alternative')
#    msg.attach(msg_alt)

    # Replace image reference in HTML (assumes <img src="cid:photo1"> in HTML)
#    html_with_cid = html_content_english.replace('Alara_and_Alexis.PNG', 'cid:photo1')
#    msg_alt.attach(MIMEText(html_with_cid, 'html'))

    # Attach image
#    img = MIMEImage(img_data)
#    img.add_header('Content-ID', '<photo1>')
#    msg.attach(img)

    # Send email
#    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
#        server.starttls()
#        server.login(SENDER_EMAIL, SENDER_PASSWORD)
#        server.sendmail(SENDER_EMAIL, recipient, msg.as_string())

#    print(f"Sent to {recipient}")
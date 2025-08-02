from scipy.spatial import distance
from pygame import mixer
from twilio.rest import Client
import cv2
import time
import os

# Initialize Pygame mixer for alert sound
mixer.init()
mixer.music.load("music.wav")

# Twilio credentials (use environment variables for security)
account_sid = os.getenv("TWILIO_ACCOUNT_SID", "your_account_sid_here")
auth_token = os.getenv("TWILIO_AUTH_TOKEN", "your_auth_token_here")
whatsapp_from = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
whatsapp_to = os.getenv("TWILIO_WHATSAPP_TO", "whatsapp:+your_phone_number")

def send_whatsapp_alert():
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_=whatsapp_from,
        body="Drowsiness detected! Please take a break.",
        to=whatsapp_to
    )
    print("WhatsApp message sent. SID:", message.sid)

def eye_aspect_ratio(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Load Haar cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

cap = cv2.VideoCapture(0)

thresh = 0.25  # not used with Haar but kept for future extension
frame_check = 20
flag = 0
last_alert_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray)

        if len(eyes) >= 2:
            flag = 0  # eyes detected
        else:
            flag += 1

        if flag >= frame_check:
            current_time = time.time()
            if current_time - last_alert_time > 30:  # avoid spam
                cv2.putText(frame, "DROWSINESS ALERT!", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                mixer.music.play()
                send_whatsapp_alert()
                last_alert_time = current_time
                flag = 0

    cv2.imshow("Drowsiness Detection", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

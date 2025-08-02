# Vision-Based Drowsiness Detection

A real-time drowsiness detection system using computer vision and OpenCV.

## Features
- Real-time face and eye detection using Haar cascades
- Drowsiness alert system with audio notifications
- WhatsApp alerts via Twilio integration
- Configurable sensitivity and timing parameters

## Requirements
- Python 3.7+
- OpenCV (`pip install opencv-python`)
- pygame (`pip install pygame`)
- scipy (`pip install scipy`)
- twilio (`pip install twilio`)

## Installation
1. Clone this repository
2. Install dependencies:
   ```bash
   pip install opencv-python pygame scipy twilio
   ```
3. Download the shape predictor model file:
   - Download `shape_predictor_68_face_landmarks.dat` from dlib model repository
   - Place it in the project directory

4. Add your own audio file:
   - Add a `music.wav` file for alert notifications
   - Or modify the code to use a different audio file

5. Configure Twilio credentials:
   - Copy `.env.example` to `.env`
   - Fill in your Twilio credentials in the `.env` file
   - Or set environment variables directly

## Environment Variables
Set these environment variables for Twilio integration:
- `TWILIO_ACCOUNT_SID`: Your Twilio Account SID
- `TWILIO_AUTH_TOKEN`: Your Twilio Auth Token  
- `TWILIO_WHATSAPP_FROM`: Twilio WhatsApp number (usually whatsapp:+14155238886)
- `TWILIO_WHATSAPP_TO`: Your WhatsApp number (format: whatsapp:+1234567890)

## Usage
```bash
python DrowsinessDetection.py
```

Press `q` to quit the application.

## Files
- `DrowsinessDetection.py` - Main detection script
- `.env.example` - Example environment variables file
- `shape_predictor_68_face_landmarks.dat` - Face landmark model (download separately)
- `music.wav` - Alert audio file (add your own)

## Note
Large files (model and audio) are not included in the repository for size reasons. Please download/add them separately as described in the installation instructions.

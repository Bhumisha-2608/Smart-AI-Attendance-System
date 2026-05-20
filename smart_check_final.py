import cv2
import os
import numpy as np
import requests
import sys

# 1. Configuration
API_URL = "http://127.0.0.1:8000/mark-attendance/"
FACES_PATH = "media/student_faces"

# Initialize OpenCV
recognizer = cv2.face.LBPHFaceRecognizer_create()
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

labels = []
faces_data = []
label_map = {} 

print("System Initializing...")

# 2. Train the Recognizer
current_id = 0
if not os.path.exists(FACES_PATH):
    print(f"Error: {FACES_PATH} not found.")
    sys.exit()

for roll_dir in os.listdir(FACES_PATH):
    student_path = os.path.join(FACES_PATH, roll_dir)
    if os.path.isdir(student_path):
        label_map[current_id] = roll_dir
        for img_name in os.listdir(student_path):
            img_path = os.path.join(student_path, img_name)
            gray_img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if gray_img is not None:
                faces_data.append(gray_img)
                labels.append(current_id)
        current_id += 1

if len(faces_data) > 0:
    recognizer.train(faces_data, np.array(labels))
else:
    print("No training data found.")
    sys.exit()

# 3. Real-Time Detection
cap = cv2.VideoCapture(0)
marked_rolls = set()
window_name = 'Smart Attendance Scanner'

while True:
    ret, frame = cap.read()
    if not ret: break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        id_, confidence = recognizer.predict(roi_gray)

        if confidence < 75: 
            roll_no = label_map[id_]
            color = (0, 255, 0)
            status = f"Roll: {roll_no}"
            
            if roll_no not in marked_rolls:
                try:
                    requests.post(API_URL, data={'roll_number': roll_no})
                    marked_rolls.add(roll_no)
                except: pass
        else:
            status = "Unknown"
            color = (0, 0, 255)

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, status, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.imshow(window_name, frame)
    
    # KEY FIX: This checks for 'q' AND if the user clicks the "X" button on the window
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()
sys.exit(0) # Ensures the process kills itself
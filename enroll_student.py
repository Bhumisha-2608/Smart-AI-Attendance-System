import cv2
import os
import sys

# Configuration
SAVE_PATH = "media/student_faces"
if not os.path.exists(SAVE_PATH):
    os.makedirs(SAVE_PATH)

# Use the default camera
cap = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# For enrollment, we need to know which roll number to save images for
# In a full system, you'd pass this as an argument, but for now, 
# it will look for the latest folder or you can manually set it.
print("Starting enrollment... Please look at the camera.")

# We will ask for the roll number via a simple OpenCV input trick or just a prompt
# For a smoother web experience, we usually look for the last created student.
roll_number = input("Enter Roll Number again to confirm: ")
student_dir = os.path.join(SAVE_PATH, str(roll_number))

if not os.path.exists(student_dir):
    os.makedirs(student_dir)

count = 0
window_name = "Student Enrollment - Capture"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        # Save the captured face image
        face_img = gray[y:y+h, x:x+w]
        file_name = f"{student_dir}/{count}.jpg"
        cv2.imwrite(file_name, face_img)
        
        # Draw a rectangle for feedback
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(frame, f"Captured: {count}/20", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow(window_name, frame)

    # Stop if 'q' is pressed, 20 photos are taken, or "X" button is clicked
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or count >= 20 or cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        break

print(f"Successfully captured images for {roll_number}")
cap.release()
cv2.destroyAllWindows()
sys.exit(0)
import cv2
import mediapipe as mp

# Direct access to the solutions
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# Open the webcam
video_capture = cv2.VideoCapture(0)

print("Starting Smart Recognition... Press 'q' to quit.")

# Initialize the face detection logic
with mp_face_detection.FaceDetection(
    model_selection=0, min_detection_confidence=0.5) as face_detector:
    
    while video_capture.isOpened():
        ret, frame = video_capture.read()
        if not ret:
            print("Ignoring empty camera frame.")
            break

        # Improve performance by marking the image as not writeable to pass by reference
        frame.flags.writeable = False
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_detector.process(frame)

        # Draw the face detection annotations on the image.
        frame.flags.writeable = True
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        if results.detections:
            for detection in results.detections:
                mp_drawing.draw_detection(frame, detection)
                cv2.putText(frame, "Face Recognized", (10, 30), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Display the resulting frame
        cv2.imshow('Mediapipe Face Detection', frame)

        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

video_capture.release()
cv2.destroyAllWindows()
import cv2
from cvzone.FaceDetectionModule import FaceDetector

# Initialize the webcam (0 is usually the built-in cam)
cap = cv2.VideoCapture(0)

# Initialize the FaceDetector
# minDetectionCon: Minimum confidence value (0.5 is 50%)
detector = FaceDetector(minDetectionCon=0.5)

print("Starting Smart Recognition... Press 'q' to quit.")

while True:
    # Get the image from the webcam
    success, img = cap.read()
    if not success:
        break

    # Find faces in the image
    # img is the image, bboxs is the list of Bounding Boxes
    img, bboxs = detector.findFaces(img)

    # If faces are found
    if bboxs:
        # bboxs[0] is the first face detected
        # center is the (x,y) of the middle of the face
        center = bboxs[0]["center"]
        cv2.putText(img, "STUDENT DETECTED", (center[0]-100, center[1]-150), 
                    cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

    # Display the image
    cv2.imshow("Smart Attendance System", img)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
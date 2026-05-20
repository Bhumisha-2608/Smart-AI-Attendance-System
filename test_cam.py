import cv2

# Open the webcam
video_capture = cv2.VideoCapture(0)

print("Press 'q' to quit the camera window")

while True:
    # Capture frame-by-frame
    ret, frame = video_capture.read()

    # Display the resulting image
    cv2.imshow('Video', frame)

    # Hit 'q' on the keyboard to quit!
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam
video_capture.release()
cv2.destroyAllWindows()
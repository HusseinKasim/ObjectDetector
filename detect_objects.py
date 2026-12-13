import cv2

# Start webcam stream
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open video stream.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Display the resulting frame
    cv2.imshow('Webcam Stream', frame)

    # Press Esc to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('\x1b'):
        break

# Release the video capture object and close all windows
cap.release()
cv2.destroyAllWindows()




import cv2

# Open your webcam
camera = cv2.VideoCapture(0)

# Check if camera opened successfully
if not camera.isOpened():
    print("Error: Could not open camera")
    print("Try a different camera index or check camera permissions")
    exit()

print("Camera opened successfully!")

while True:
    # Grab a frame from camera
    success, image = camera.read()

    # Check if frame was captured
    if not success or image is None:
        print("Error: Failed to capture frame from camera")
        break

    # Show it on screen
    cv2.imshow("Braille Reader", image)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
import cv2

# Open your webcam
camera = cv2.VideoCapture(0)

while True:
    # Grab a frame from camera
    success, image = camera.read()
    
    # Show it on screen
    cv2.imshow("Braille Reader", image)
    
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

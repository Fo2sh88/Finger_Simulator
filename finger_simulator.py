# ============ IMPORT LIBRARIES ============
import cv2              # OpenCV: for video capture and drawing
import mediapipe as mp  # MediaPipe: detects hands and fingers

# ============ SETUP MEDIAPIPE HAND DETECTOR ============
mp_hands = mp.solutions.hands          # Load hand detection module
mp_drawing = mp.solutions.drawing_utils  # Helper to draw hand landmarks
hands = mp_hands.Hands(                # Create hand detector object
    static_image_mode=False,           # We're using video (not single images)
    max_num_hands=2,                   # Detect up to 2 hands
    min_detection_confidence=0.7,      # Only show hands we're 70%+ sure about
    min_tracking_confidence=0.5        # Keep tracking even if hand moves fast
)

# ============ START WEBCAM ============
cap = cv2.VideoCapture(0)  # Open your default camera (laptop webcam)

# ============ VIDEO SAVING SETUP ============
# Get video properties
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))
size = (frame_width, frame_height)

# Initialize VideoWriter
# We use 'MJPG' codec for .avi files. You can also use 'mp4v' for .mp4
out = cv2.VideoWriter('finger_simulation_output.avi', 
                      cv2.VideoWriter_fourcc(*'MJPG'),
                      20, size)

# ============ MAIN LOOP: Process each video frame ============
while cap.isOpened():      # Keep running while camera is open
    success, image = cap.read()  # Read one frame from camera
    if not success:              # If frame failed (e.g. camera busy), skip
        continue

    # Flip image horizontally (so it feels like a mirror)
    image = cv2.flip(image, 1)

    # Convert image from BGR (OpenCV format) to RGB (MediaPipe format)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Tell MediaPipe: "Analyze this image for hands"
    results = hands.process(image_rgb)

    # ============ IF HANDS FOUND ============
    if results.multi_hand_landmarks:  # If at least 1 hand detected
        for hand_landmarks in results.multi_hand_landmarks:  # Loop through each hand
            
            # DRAW HAND SKELETON (lines between joints)
            mp_drawing.draw_landmarks(
                image,                    # Draw on this image
                hand_landmarks,           # Use these hand points
                mp_hands.HAND_CONNECTIONS # Connect joints with lines
            )
            
            # LIST OF FINGERTIP LANDMARK IDs (MediaPipe's numbering system):
            # 4 = Thumb tip, 8 = Index tip, 12 = Middle tip, 16 = Ring tip, 20 = Pinky tip
            fingertips = [4, 8, 12, 16, 20]
            
            # DRAW CIRCLE ON EACH FINGERTIP
            for tip_id in fingertips:
                # Get x,y coordinates of this fingertip (normalized 0.0 to 1.0)
                x = hand_landmarks.landmark[tip_id].x
                y = hand_landmarks.landmark[tip_id].y
                
                # Convert to pixel coordinates (width × x, height × y)
                h, w, _ = image.shape
                px = int(x * w)
                py = int(y * h)
                
                # Draw big green circle on fingertip
                cv2.circle(image, (px, py), 12, (0, 255, 0), -1)  # -1 = filled circle

    # ============ SHOW RESULT ON SCREEN ============
    cv2.imshow('Finger Simulator ✋', image)  # Show processed frame in window
    
    # Save frame to video
    out.write(image)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ============ CLEANUP ============
cap.release()        # Turn off camera
out.release()        # Save video file
cv2.destroyAllWindows()  # Close window
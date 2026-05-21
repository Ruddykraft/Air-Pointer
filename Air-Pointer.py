import cv2
import mediapipe as mp
import math
import ctypes
import time

user32 = ctypes.windll.user32
def move_instant(x, y): 
    ctypes.windll.user32.SetCursorPos(x, y)

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils
time.sleep(1)
pre_x1 = pre_y1 = None
pre_x2 = pre_y2 = None
pre_x3 = pre_y3 = None
smooth_factor = 0.6 # Lower = Smoother (0.1-0.9)
pinch_frames = 0
release_frames = 0
is_pressed = False

#Camera Preferences
cam = int(input('Camera Device(1, 2, 3...): ')) # For Multiple Cameras -> Default = 1
flip = input('Flip Image? (YES or NO): ')
cap = cv2.VideoCapture(cam - 1)

#Resolution Metrics
camW = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
camH = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
scrW = user32.GetSystemMetrics(0)
scrH = user32.GetSystemMetrics(1)

cv2.namedWindow("Hand Control", cv2.WINDOW_NORMAL)

def dist(lmList, p1, p2):
    x1, y1 = lmList[p1]
    x2, y2 = lmList[p2]
    return math.hypot(x2 - x1, y2 - y1)

while True:
    time.sleep(0.001)
    success, img = cap.read()

    if not success:
        print("Failed to read the image.")
        break
    if flip.lower() == 'yes':
        img = cv2.flip(img, 1)

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    #Hand Detection
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lmList = []
            for lm in handLms.landmark:  
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append((cx, cy))
            
            x1, y1 = lmList[9]
            x2, y2 = lmList[4]
            x3, y3 = lmList[8]

            if pre_x1 is None:
                pre_x1, pre_y1 = x1, y1
            x1 = int(pre_x1 * (1 - smooth_factor) + x1 * smooth_factor)
            y1 = int(pre_y1 * (1 - smooth_factor) + y1 * smooth_factor)
            pre_x1, pre_y1 = x1, y1
            X1, Y1 = int((x1 - (camW-(camW*0.6))/2) * scrW/(camW*0.6)), int((y1 - (camH-(camH*0.3))/2) * scrH/(camH*0.3)) #Resizing Usable Space
            move_instant(X1, Y1) #Moving Pointer
            cv2.circle(img, (x1, y1), 5, (255, 0, 255), -1)

            if pre_x2 is None:
                pre_x2, pre_y2 = x2, y2
            x2 = int(pre_x2 * (1 - smooth_factor) + x2 * smooth_factor)
            y2 = int(pre_y2 * (1 - smooth_factor) + y2 * smooth_factor)
            pre_x2, pre_y2 = x2, y2
            cv2.circle(img, (x2, y2), 5, (255, 0, 255), -1)

            if pre_x3 is None:
                pre_x3, pre_y3 = x3, y3
            x3 = int(pre_x3 * (1 - smooth_factor) + x3 * smooth_factor)
            y3 = int(pre_y3 * (1 - smooth_factor) + y3 * smooth_factor)
            pre_x3, pre_y3 = x3, y3
            cv2.circle(img, (x3, y3), 5, (255, 0, 255), -1)

            #Pinch Detection
            thumb_to_index = dist(lmList, 4, 8)   
            palm_ref = dist(lmList, 0, 9)        
            ratio = thumb_to_index / palm_ref    
            ratio = round(ratio, 2)             

            cv2.putText(img, f"Ratio: {ratio}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)

            #LeftClick
            if ratio < 0.30: #Click
                pinch_frames += 1
                release_frames = 0
            elif ratio > 0.40: #Release
                release_frames += 1
                pinch_frames = 0
            else:
                pinch_frames = 0
                release_frames = 0

            if pinch_frames >= 3 and not is_pressed:
                user32.mouse_event(0x0002, 0, 0, 0, 0)
                is_pressed = True
            if release_frames >= 3 and is_pressed:
                user32.mouse_event(0x0004, 0, 0, 0, 0)
                is_pressed = False

    cv2.imshow("Hand Control", img)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
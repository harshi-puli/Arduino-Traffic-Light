import cv2, time, serial
import mediapipe as mp
from serial.tools import list_ports

port = next(p.device for p in list_ports.comports() if "usb" in p.device)
arduino = serial.Serial(port, 9600)
hands = mp.solutions.hands.Hands(max_num_hands=1)
camera = cv2.VideoCapture(0)   # try 1 if this is the wrong camera

# label, command, position (as a fraction of the screen)
options = [("Jingle Bells", "1", 0.20, 0.25), ("Birthday", "2", 0.80, 0.25),
           ("Original", "3", 0.20, 0.75), ("Stop", "s", 0.80, 0.75)]
hover, since, sent = None, 0, False

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera image")
        break
    frame = cv2.flip(frame, 1)   # mirror
    h, w = frame.shape[:2]
    result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    tip = None
    if result.multi_hand_landmarks:
        p = result.multi_hand_landmarks[0].landmark[8]   # index fingertip
        tip = (int(p.x * w), int(p.y * h))

    touching = None
    for name, cmd, fx, fy in options:
        x, y, r = int(fx * w), int(fy * h), int(w * 0.11)
        color = (255, 200, 0)
        if tip and (tip[0] - x) ** 2 + (tip[1] - y) ** 2 < r * r:
            touching, color = cmd, (0, 255, 0)
            done = min((time.time() - since) / 1.0, 1) if hover == cmd else 0
            cv2.ellipse(frame, (x, y), (r + 10, r + 10), -90, 0, 360 * done, color, 8)
        cv2.circle(frame, (x, y), r, color, 3)
        cv2.putText(frame, name, (x - r + 10, y + 8), cv2.FONT_HERSHEY_SIMPLEX,
                    w / 1600, color, 2)

    if touching != hover:
        hover, since, sent = touching, time.time(), False
    elif hover and not sent and time.time() - since >= 1.0:
        arduino.write(hover.encode())
        sent = True

    if tip:
        cv2.circle(frame, tip, 12, (0, 0, 255), -1)
    cv2.imshow("Air Jukebox (press q to quit)", frame)
    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
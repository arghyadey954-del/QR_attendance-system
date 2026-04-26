import cv2
import time
import os
def beep():
    os.system('afplay /System/Library/Sounds/Ping.aiff')
cap = cv2.VideoCapture(0)
names = []
last_seen = {}  
COOLDOWN = 2    
fob = open('attendance.txt', 'a+')


def enterData(z):
    if z in names:
        pass
    else:
        names.append(z)
        fob.write(z + '\n')
    return names

print('Reading code........')

def checkData(data):
    if data in names:
        return  
    else:
        print(f"{len(names) + 1}. {data} -> Present done")
        enterData(data)
        beep()  

detector = cv2.QRCodeDetector()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    data, bbox, _ = detector.detectAndDecode(frame)

    if data:
        checkData(data)

    cv2.imshow("QR Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
fob.close()
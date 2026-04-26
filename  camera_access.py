import cv2
import time

cap = cv2.VideoCapture(0)
names = []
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
        print('Already present')
    else:
        print('\n' + str(len(names) + 1) + '\n' + 'Present done')
        enterData(data)

# OpenCV QR code detector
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
import cv2
url = "http://10.129.177.195:8080/video"
cap = cv2.VideoCapture(url)
while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera tidak terhubung...")
        continue
    cv2.imshow("IP Camera", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
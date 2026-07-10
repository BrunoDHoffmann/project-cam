import cv2 as cv
from ultralytics import YOLO

cap = cv.VideoCapture('data/transito_teste.mp4')
modelo = YOLO('yolov8n.pt')

while True:
    ret, frame = cap.read()
    
    if not ret:
        break

    resultados = modelo(frame, verbose=False)

    for box in resultados[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    cv.imshow('Mp4', frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()
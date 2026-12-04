import cv2

video = cv2.VideoCapture(0)

if video.isOpened():
    while cv2.waitKey(1) != ord('q'):
        ret, frame = video.read()
        if ret:
            # Si hay un nuevo frame
            cv2.imshow("Video", frame)
    video.release()
else:
    print("Upppsss, no hay camara")   
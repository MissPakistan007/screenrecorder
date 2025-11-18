import cv2
import pyautogui as p
import numpy as np

resolution = p.size()

filename = input("Enter the filename to save: ")


if filename.endswith(".mp4"):
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
else:
    fourcc = cv2.VideoWriter_fourcc(*"XVID")

fps = 30.0
out = cv2.VideoWriter(filename, fourcc, fps, (resolution))

cv2.namedWindow("Recording", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Recording", 480, 270)

while True:
    img = p.screenshot()
    frame = np.array(img)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    out.write(frame)
    cv2.imshow("Recording", frame)

    if cv2.waitKey(1) == ord("q"):
        break

out.release()
cv2.destroyAllWindows()

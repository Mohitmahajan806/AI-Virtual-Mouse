import cv2
from ai_virtual_mouse import AIVirtualMouse

mouse = AIVirtualMouse()

camera = cv2.VideoCapture(0)

camera.set(3, 640)
camera.set(4, 480)

print("AI Virtual Mouse Started")
print("Index finger = Move")
print("Thumb + Index = Left Click")
print("Thumb + Middle = Right Click")
print("Press Q to quit")

while True:

    success, frame = camera.read()

    if not success:
        print("Camera could not be opened.")
        break

    frame, action = mouse.process_frame(frame)

    cv2.putText(
        frame,
        "Action: " + action,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "Index = Move | Thumb+Index = Left Click",
        (20, 440),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    cv2.putText(
        frame,
        "Thumb+Middle = Right Click | Q = Quit",
        (20, 465),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    cv2.imshow("AI Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

mouse.close()
import cv2

def play_video(speed, title):
    cap = cv2.VideoCapture("video.mp4")

    if not cap.isOpened():
        print("Video not found")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30

    delay = int((1000 / fps) * speed)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow(title, frame)

        # Press Q to stop the video
        if cv2.waitKey(max(1, delay)) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


# Play video in slow motion
print("Playing Slow Motion Video")
play_video(2, "Slow Motion")

# Play video in fast motion
print("Playing Fast Motion Video")
play_video(0.5, "Fast Motion")

print("Video processing completed!")

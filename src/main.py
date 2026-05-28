import os
import cv2
import pandas as pd

from pose_extraction.mediapipe_pose import (
initialize_pose_model,
process_frame,
draw_pose_landmarks
)

from pose_extraction.landmark_extraction import (
create_dataframe_columns,
extract_landmarks
)

INPUT_DIRECTORY = "data/videos"
OUTPUT_DIRECTORY = "data/csv"

def process_videos(directory):

```
pose_model = initialize_pose_model()

for file_name in os.listdir(directory):

    full_path = os.path.join(directory, file_name)

    if os.path.isfile(full_path) and file_name.endswith(".mp4"):

        print(f"Processing: {file_name}")

        cap = cv2.VideoCapture(full_path)

        columns = create_dataframe_columns()
        video_results = pd.DataFrame(columns=columns)

        while cap.isOpened():

            ret, frame = cap.read()

            if not ret:
                break

            frame = cv2.resize(frame, (480, 320))

            results = process_frame(frame, pose_model)

            row_data = extract_landmarks(results, frame.shape)

            if row_data:
                video_results = pd.concat(
                    [video_results, pd.DataFrame([row_data])],
                    ignore_index=True
                )

                frame = draw_pose_landmarks(frame, results)

            cv2.imshow("Pose Detection", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()

        output_file = os.path.join(
            OUTPUT_DIRECTORY,
            f"{os.path.splitext(file_name)[0]}.csv"
        )

        video_results.to_csv(output_file, index=False)

        print(f"Saved: {output_file}")

cv2.destroyAllWindows()
```

if **name** == "**main**":
process_videos(INPUT_DIRECTORY)

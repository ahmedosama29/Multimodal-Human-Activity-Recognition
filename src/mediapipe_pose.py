import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

def initialize_pose_model():
return mp_pose.Pose(
min_detection_confidence=0.25,
min_tracking_confidence=0.25
)

def process_frame(frame, pose_model):
rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
results = pose_model.process(rgb_frame)
return results

def draw_pose_landmarks(frame, results):
if results.pose_landmarks:
mp_drawing.draw_landmarks(
frame,
results.pose_landmarks,
mp_pose.POSE_CONNECTIONS
)

```
return frame
```

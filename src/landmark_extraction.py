import pandas as pd

BODY_PARTS = {
"Left_Shoulder": [11],
"Right_Shoulder": [12],
"Left_Elbow": [13],
"Right_Elbow": [14],
"Left_Wrist": [15],
"Right_Wrist": [16],
"Left_Pinky": [17],
"Right_Pinky": [18],
"Left_Index": [19],
"Right_Index": [20],
"Left_Thumb": [21],
"Right_Thumb": [22],
"Left_Hip": [23],
"Right_Hip": [24],
"Left_Knee": [25],
"Right_Knee": [26],
"Left_Ankle": [27],
"Right_Ankle": [28],
"Left_Heel": [29],
"Right_Heel": [30],
"Left_Foot_Index": [31],
"Right_Foot_Index": [32],
}

def create_dataframe_columns():
return [
f"{part}_{coord}"
for part in BODY_PARTS
for coord in ["X", "Y", "Z"]
]

def extract_landmarks(results, frame_shape):
row_data = {}

```
if not results.pose_landmarks:
    return row_data

for part, indices in BODY_PARTS.items():
    for i in indices:
        landmark = results.pose_landmarks.landmark[i]

        row_data[f"{part}_X"] = landmark.x * frame_shape[1]
        row_data[f"{part}_Y"] = landmark.y * frame_shape[0]
        row_data[f"{part}_Z"] = landmark.z

return row_data
```

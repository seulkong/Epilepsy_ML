import os
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = np.load(os.path.join(BASE_DIR, 'data_ds004100', 'timeseries_dataset.npz'))
X_seq = data['X_seq']
y = data['y']
groups = data['groups']

for i in range(len(y)):
    seq = X_seq[i]
    valid_len = len(seq)
    for j in range(len(seq)):
        if np.all(seq[j] == 0):
            valid_len = j
            break
    if valid_len == 0:
        continue

    velocity = seq[:valid_len, 5]
    mean_vel = np.mean(velocity)

    if y[i] == 1 and mean_vel < 4.0:  #### 성공 환자(1) 중 국소 체류(< 4.0 mm/s) 대표 사례 추출
        print(f'Success Patient: {groups[i]} (idx {i}), Mean Vel: {mean_vel:.2f} mm/s')

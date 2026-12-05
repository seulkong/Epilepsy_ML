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

    if y[i] == 0 and mean_vel > 9.24:  #### 실패 환자(0) 중 임계값(9.24 mm/s) 초과 고속 확산 사례 추출
        print(f'Failure Patient: {groups[i]} (idx {i}), Mean Vel: {mean_vel:.2f} mm/s')

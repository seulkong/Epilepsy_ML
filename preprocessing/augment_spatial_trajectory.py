import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def add_advanced_trajectory_features(df):
    """3D 공간 궤적 비율 파생 변수 생성"""
    df_feat = df.copy()
    eps = 1e-5

    df_feat['velocity_peak_to_mean_ratio'] = df_feat['velocity_max'] / (df_feat['velocity_mean'] + eps)
    df_feat['dispersion_to_resect_ratio'] = df_feat['trajectory_dispersion'] / (df_feat['mean_dist_to_resect'] + eps)
    df_feat['directional_cosine_to_resect'] = df_feat['min_dist_to_resect'] / (df_feat['mean_dist_to_resect'] + eps)
    df_feat['velocity_dynamics_ratio'] = (df_feat['velocity_max'] - df_feat['velocity_mean']) / (df_feat['velocity_mean'] + eps)

    return df_feat


def augment_train_fold_only(df_train, num_augmented_copies=2, jitter_std_mm=1.0, random_state=42):
    """학습 fold에만 가우시안 노이즈(±1.0mm)를 적용해 데이터 누수 방지"""
    np.random.seed(random_state)
    augmented_dfs = [df_train.copy()]

    spatial_cols = [
        'min_dist_to_resect', 'mean_dist_to_resect', 'initial_soz_resect_dist',
        'velocity_mean', 'velocity_max', 'trajectory_dispersion'
    ]

    for i in range(num_augmented_copies):
        df_aug = df_train.copy()
        for col in spatial_cols:
            if col in df_aug.columns:
                noise = np.random.normal(0.0, jitter_std_mm, size=len(df_aug))
                df_aug[col] = np.maximum(0.001, df_aug[col] + noise)

        df_aug['run_id'] = df_aug['run_id'].astype(str) + f'_aug{i + 1}'
        augmented_dfs.append(df_aug)

    df_combined = pd.concat(augmented_dfs, ignore_index=True)
    return add_advanced_trajectory_features(df_combined)


if __name__ == '__main__':
    csv_in = os.path.join(BASE_DIR, 'data_ds004100', 'preprocessed_features.csv')
    df_raw = pd.read_csv(csv_in)
    print(f'데이터 로드 완료: {len(df_raw)}건 / 환자 {df_raw["participant_id"].nunique()}명')

    df_aug = augment_train_fold_only(df_raw, num_augmented_copies=2)
    out_csv = os.path.join(BASE_DIR, 'data_ds004100', 'preprocessed_features_option2_augmented.csv')
    df_aug.to_csv(out_csv, index=False)
    print(f'증강 저장 완료: {out_csv} ({df_aug.shape[0]}행, {df_aug.shape[1]}열)')

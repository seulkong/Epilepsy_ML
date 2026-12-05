import os
import pandas as pd
from Grouping_compare import evaluate_feature_subset, GROUP_A_FEATURES

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    df_full = pd.read_csv(os.path.join(BASE_DIR, 'data_ds004100', 'preprocessed_features.csv'))
    df_30s = pd.read_csv(os.path.join(BASE_DIR, 'data_ds004100', 'preprocessed_features_30s.csv'))
    df_late = pd.read_csv(os.path.join(BASE_DIR, 'data_ds004100', 'preprocessed_features_30_to_60s.csv'))

    print(f'데이터 로드 - Full: {len(df_full)}건, 0-30s: {len(df_30s)}건, 30-60s: {len(df_late)}건\n')

    res_30s = evaluate_feature_subset(df_30s, GROUP_A_FEATURES, n_splits=5)  #### 초기 0-30s 구간 평가
    res_30s['Window'] = '1. Early (0-30s)'

    res_late = evaluate_feature_subset(df_late, GROUP_A_FEATURES, n_splits=5)  #### 후기 30-60s 구간 평가 (성능 급락 확인)
    res_late['Window'] = '2. Late (30-60s)'

    res_full = evaluate_feature_subset(df_full, GROUP_A_FEATURES, n_splits=5)  #### 전체 발작 구간 기준 평가
    res_full['Window'] = '3. Full Seizure'

    combined = pd.concat([res_30s, res_late, res_full], ignore_index=True)
    combined.sort_values(by=['Model', 'Window'], inplace=True)
    print(combined.to_string(index=False))

    out_path = os.path.join(BASE_DIR, 'experiments', 'experiment_3_way_window_comparison.csv')
    combined.to_csv(out_path, index=False)
    print(f'\n저장 완료: {out_path}')


if __name__ == '__main__':
    main()

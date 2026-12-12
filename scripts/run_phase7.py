"""Phase 7 Master Execution Script: Independent Test Evaluation & Explainability."""

import json
from pathlib import Path
import numpy as np
import pandas as pd

from vanguard.models.phase7_evaluation import (
    PHASE7_RESULTS_DIR,
    PHASE7_MODELS_DIR,
    PHASE7_PLOTS_DIR,
    PHASE7_REPORTS_DIR,
    build_f2_predictor_list,
    compute_evaluation_metrics,
    compute_feature_importance,
    generate_evaluation_plots,
    load_and_verify_test_dataset,
    load_phase6_best_hyperparameters,
    prepare_full_training_data,
    prepare_test_terminal_features,
    run_shap_explainability,
    run_test_evaluation,
    train_and_save_final_model,
)


def run_phase7():
    print("=" * 70)
    print("VANGUARD PHASE 7: INDEPENDENT TEST EVALUATION & EXPLAINABILITY")
    print("=" * 70)

    # 1. Verify Test Dataset
    print("\n[Step 1/8] Verifying official FD001 test data and RUL reference...")
    test_df, rul_ref = load_and_verify_test_dataset()
    print(f"  -> Test dataset loaded: {test_df['unit_number'].nunique()} engines, {len(test_df)} observations")
    print(f"  -> Ground truth RUL loaded: {len(rul_ref)} references (min: {rul_ref.min()}, max: {rul_ref.max()}, mean: {rul_ref.mean():.2f})")

    # 2. Reconstruct F2 Feature Pipeline & Predictor Columns
    print("\n[Step 2/8] Reconstructing F2 temporal feature pipeline (150 predictors)...")
    predictor_columns = build_f2_predictor_list()
    print(f"  -> Verified predictor count: {len(predictor_columns)}")

    # 3. Prepare Full Training Data (100 engines)
    print("\n[Step 3/8] Loading and preparing full 100-engine training dataset...")
    x_train, y_train = prepare_full_training_data(predictor_columns=predictor_columns)
    print(f"  -> Full training matrix shape: {x_train.shape}, target mean RUL: {y_train.mean():.2f}")

    # 4. Load Phase 6 Hyperparameters & Train Final Model
    print("\n[Step 4/8] Training final champion XGBoost model on full training set...")
    parameters = load_phase6_best_hyperparameters()
    print(f"  -> Loaded hyperparameters: n_estimators={parameters.get('n_estimators')}, max_depth={parameters.get('max_depth')}, lr={parameters.get('learning_rate'):.4f}")
    pipeline = train_and_save_final_model(
        x_train,
        y_train,
        predictor_columns=predictor_columns,
        parameters=parameters,
        output_dir=PHASE7_MODELS_DIR,
    )
    print(f"  -> Final model and artifacts saved to {PHASE7_MODELS_DIR}")

    # 5. Transform Test Set & Predict Terminal Cycles
    print("\n[Step 5/8] Transforming test trajectories and predicting terminal RUL...")
    terminal_meta, x_test_terminal = prepare_test_terminal_features(test_df, predictor_columns=predictor_columns)
    pred_df, metrics = run_test_evaluation(pipeline, terminal_meta, x_test_terminal, rul_ref)

    # Save test predictions & metrics
    PHASE7_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    pred_path = PHASE7_RESULTS_DIR / "test_predictions.csv"
    pred_df.to_csv(pred_path, index=False)
    print(f"  -> Saved test predictions to {pred_path}")

    metrics_df = pd.DataFrame([metrics])
    metrics_path = PHASE7_RESULTS_DIR / "test_metrics.csv"
    metrics_df.to_csv(metrics_path, index=False)
    print(f"  -> Saved test metrics to {metrics_path}")

    # Print Key Metrics
    print("\n" + "-" * 50)
    print("OFFICIAL FD001 INDEPENDENT TEST PERFORMANCE:")
    print(f"  RMSE:                     {metrics['rmse']:.3f} cycles")
    print(f"  MAE:                      {metrics['mae']:.3f} cycles")
    print(f"  R²:                       {metrics['r2']:.4f}")
    print(f"  NASA Asymmetric Score:    {metrics['nasa_score']:.1f}")
    print(f"  Median Absolute Error:    {metrics['median_absolute_error']:.3f} cycles")
    print(f"  Accuracy (within ±10 c):  {metrics['pct_within_10']:.1f}%")
    print(f"  Accuracy (within ±20 c):  {metrics['pct_within_20']:.1f}%")
    print(f"  Accuracy (within ±30 c):  {metrics['pct_within_30']:.1f}%")
    print("-" * 50)

    # 6. Engine-Level Error Analysis
    print("\n[Step 6/8] Generating engine-level error and residual analysis...")
    engine_analysis = pred_df.sort_values("absolute_error", ascending=False).reset_index(drop=True)
    engine_path = PHASE7_RESULTS_DIR / "engine_error_analysis.csv"
    engine_analysis.to_csv(engine_path, index=False)
    print(f"  -> Saved engine-level error analysis to {engine_path}")
    print(f"  -> Top 3 worst engines (max absolute error):")
    for _, r in engine_analysis.head(3).iterrows():
        print(f"     Engine {int(r['unit_number'])}: actual RUL={r['actual_rul']}, pred RUL={r['predicted_rul']}, error={r['prediction_error']}")

    # 7. Feature Importance Analysis
    print("\n[Step 7/8] Computing native and permutation feature importances...")
    importance_df = compute_feature_importance(pipeline, x_test_terminal, rul_ref, predictor_columns)
    importance_path = PHASE7_RESULTS_DIR / "feature_importance.csv"
    importance_df.to_csv(importance_path, index=False)
    print(f"  -> Saved feature importances to {importance_path}")
    print("  -> Top 5 features by XGBoost Gain:")
    for _, r in importance_df.head(5).iterrows():
        print(f"     {r['feature']}: gain={r['gain']:.2f}, weight={r['weight']}")

    # 8. SHAP Explainability & Plot Generation
    print("\n[Step 8/8] Computing SHAP TreeExplainer values and generating visual plots...")
    shap_vals, explanation = run_shap_explainability(pipeline, x_test_terminal, pred_df, predictor_columns, plots_dir=PHASE7_PLOTS_DIR)

    # Save SHAP global summary tables
    shap_mean_abs = np.mean(np.abs(shap_vals), axis=0)
    shap_df = pd.DataFrame({
        "feature": predictor_columns,
        "mean_abs_shap": shap_mean_abs,
    }).sort_values("mean_abs_shap", ascending=False).reset_index(drop=True)
    shap_path = PHASE7_RESULTS_DIR / "shap_global_importance.csv"
    shap_df.to_csv(shap_path, index=False)

    shap_raw_df = pd.DataFrame(shap_vals, columns=predictor_columns)
    shap_raw_df.insert(0, "unit_number", pred_df["unit_number"].values)
    shap_raw_path = PHASE7_RESULTS_DIR / "shap_values_summary.csv"
    shap_raw_df.to_csv(shap_raw_path, index=False)

    generated_plots = generate_evaluation_plots(pred_df, importance_df, plots_dir=PHASE7_PLOTS_DIR)
    print(f"  -> Generated {len(generated_plots)} evaluation plots and SHAP visualizations in {PHASE7_PLOTS_DIR}")

    print("\n" + "=" * 70)
    print("PHASE 7 EXECUTION SUCCESSFULLY COMPLETED!")
    print("=" * 70)
    return metrics


if __name__ == "__main__":
    run_phase7()

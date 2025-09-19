def calibrate_radiocarbon_date(raw_c14_age, reservoir_effect):
    """
    Calibrates a raw radiocarbon age to a calendar age.

    Args:
        raw_c14_age (float): The uncalibrated radiocarbon age in years BP.
        reservoir_effect (float): The local reservoir effect in years (Delta R).

    Returns:
        float: The calibrated calendar age in years BP.
    """
    # This is a simplified placeholder. Real calibration involves calibration curves
    # and statistical methods (e.g., Bayesian).
    calibrated_age = raw_c14_age - reservoir_effect
    return calibrated_age

if __name__ == "__main__":
    # Example usage
    raw_age = 5000  # years BP
    delta_r = 400   # years

    cal_age = calibrate_radiocarbon_date(raw_age, delta_r)
    print(f"Raw C14 Age: {raw_age} BP")
    print(f"Reservoir Effect (Delta R): {delta_r} years")
    print(f"Calibrated Calendar Age: {cal_age} BP")

import numpy as np


def five_number_summary(x: np.ndarray) -> tuple:
    """
    Returns (minimum, q1, median, q3, maximum) as floats, with quartiles
    from np.percentile's default linear interpolation.
    """
    minimum = float(np.min(x))
    maximum = float(np.max(x))
    q1 = float(np.percentile(x, 25))
    median = float(np.percentile(x, 50))
    q3 = float(np.percentile(x, 75))

    return (minimum, q1, median, q3, maximum)


def box_plot_stats(x: np.ndarray, whisker: float = 1.5) -> dict:
    """
    Returns a dict with keys "q1", "median", "q3", "lower_whisker",
    "upper_whisker" and "outliers". The fences are q1 - whisker * IQR and
    q3 + whisker * IQR. Each whisker ends at the most extreme value of x
    that is inside its fence (inclusive), and "outliers" is a sorted
    array of the values outside the fences.
    """
    _, q1, median, q3, _ = five_number_summary(x)

    IQR = q3 - q1
    lower_fence = q1 - whisker * IQR
    upper_fence = q3 + whisker * IQR

    inside_fences = x[(x >= lower_fence) & (x <= upper_fence)]
    upper_whisker = float(np.max(inside_fences))
    lower_whisker = float(np.min(inside_fences))

    outliers = np.sort(x[(x < lower_fence) | (x > upper_fence)])
    return {"q1":q1, "median":median, "q3":q3, "lower_whisker":lower_whisker, "upper_whisker":upper_whisker, "outliers":outliers}

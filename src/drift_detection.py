import numpy as np

def calculate_psi(expected, actual, buckets=10):
    expected = np.array(expected)
    actual = np.array(actual)
    
    breakpoints = np.linspace(0, 100, buckets + 1)
    expected_perc = np.percentile(expected, breakpoints)
    actual_perc = np.percentile(actual, breakpoints)
    
    psi = 0
    for i in range(buckets):
        expected_pct = np.mean((expected >= expected_perc[i]) & (expected < expected_perc[i+1])) + 1e-6
        actual_pct = np.mean((actual >= actual_perc[i]) & (actual < actual_perc[i+1])) + 1e-6
        psi += (actual_pct - expected_pct) * np.log(actual_pct / expected_pct)
    
    return psi
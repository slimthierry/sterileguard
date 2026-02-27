"""
Infection rate calculation utilities.
Rate = (number of infections / number of patient-days) * 1000

Patient-days = bed_count * number_of_days in the period
"""


def calculate_infection_rate(infection_count: int, patient_days: int) -> float:
    """
    Calculate infection rate per 1000 patient-days.

    Args:
        infection_count: Number of infections in the period
        patient_days: Number of patient-days (beds * days)

    Returns:
        Rate per 1000 patient-days, rounded to 2 decimal places
    """
    if patient_days <= 0:
        return 0.0
    return round((infection_count / patient_days) * 1000, 2)


def calculate_patient_days(bed_count: int, days: int, occupancy_rate: float = 0.85) -> int:
    """
    Estimate patient-days for a department.

    Args:
        bed_count: Number of beds in the department
        days: Number of days in the period
        occupancy_rate: Average occupancy rate (default 85%)

    Returns:
        Estimated patient-days
    """
    return int(bed_count * days * occupancy_rate)


def rate_status(rate: float, benchmark: float) -> str:
    """
    Determine status based on rate vs benchmark comparison.

    Args:
        rate: Current infection rate
        benchmark: National benchmark rate

    Returns:
        Status string: 'good', 'warning', or 'critical'
    """
    if rate <= benchmark:
        return "good"
    elif rate <= benchmark * 1.5:
        return "warning"
    else:
        return "critical"


NATIONAL_BENCHMARKS = {
    "surgical_site": 2.5,
    "urinary": 3.8,
    "bloodstream": 1.2,
    "pneumonia": 4.5,
    "other": 5.0,
}

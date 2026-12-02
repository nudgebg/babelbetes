"""Unit conversions shared across studies and plotting."""

# mg/dL per mmol/L of glucose, the factor Tidepool uses (glucose molar mass 180.1559 g/mol).
# Converting Tidepool mmol/L values back with it restores the original integer mg/dL device readings.
MGDL_PER_MMOLL = 18.01559


def mmoll_to_mgdl(values):
    """Convert glucose from mmol/L to mg/dL."""
    return values * MGDL_PER_MMOLL

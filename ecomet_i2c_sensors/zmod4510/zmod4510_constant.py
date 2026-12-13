# Address:

ZMOD4510_ADDRESS   = 0x33      # 8 bit version

# Test measurement settings
# Number of initial measurements discarded while the sensor warms up.
WARMUP_CYCLES = 50
# Number of latest valid readings compared for stability and used in the average.
STABILITY_WINDOW = 5
# Maximum allowed spread of those readings as a percentage of their mean.
# For example, 5 means 5%: lower values require steadier readings; higher
# values accept more variation. This is a stability threshold, not accuracy.
STABILITY_TOLERANCE = 3

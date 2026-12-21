SGP40_ADDR        = 0x59


#Registers
TEST_OK                                         = 0xD400
HEATER_OFF                                 		= 0x3615                                     
MEASURE_TEST	                               	= 0x280E                                     
SOFT_RESET		                                = 0x0006
MEASURE_RAW                                		= 0x260F

DURATION_READ_RAW_VOC                            = 0.03
DURATION_WAIT_MEASURE_TEST                       = 0.32
OFFSET                                           = 0x00

# Test measurement settings
# Number of initial 1-second measurements used by the VOC algorithm blackout.
WARMUP_CYCLES = 45
# Number of latest valid readings compared for stability and used in the average.
STABILITY_WINDOW = 10
# Maximum allowed spread of those readings as a percentage of their mean.
# For example, 3 means 3%; lower values require steadier readings.
STABILITY_TOLERANCE = 3

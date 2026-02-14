"""
Configuration file for the Traffic Control System.
This module contains constant values used across the application.
"""

# Here we keep constant variable values, which we cannot change.

# Logging info
LOG_DIR: str = "logs"
LOG_FILE: str = "traffic.log"

# City signal
CITY_LOW_TRAFFIC_LIMIT: int = 20
CITY_LOW_GREEN_TIME: int = 30
CITY_HIGH_TRAFFIC_TIME: int = 60

# Highway Signal
HIGHWAY_LOW_TRAFFIC_LIMIT: int = 30
HIGHWAY_LOW_GREEN_TIME: int = 45
HIGHWAY_HIGH_TRAFFIC_TIME: int = 90

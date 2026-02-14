from signals.base_signal import TrafficSignal
from app_logger import logger
from config import (
    CITY_HIGH_TRAFFIC_TIME,
    CITY_LOW_GREEN_TIME,
    CITY_LOW_TRAFFIC_LIMIT, 
)

class CitySignal(TrafficSignal):
    """
    Represents a city traffic signal.
    """

    def green_time(self) -> int:
        """
        Calculates and returns the green signal duration for the city signal
        based on the number of vehicles.

        :return: Green signal duration in seconds
        """
        logger.info("Calculating green time for the CITY signal")
        if self._vehicle_count < CITY_LOW_TRAFFIC_LIMIT:
            return CITY_LOW_GREEN_TIME
        return CITY_HIGH_TRAFFIC_TIME
    
    def signal_type(self) -> str:
        """
        Returns the type of the signal.

        :return: Signal type as a string
        """
        return "City Signal"

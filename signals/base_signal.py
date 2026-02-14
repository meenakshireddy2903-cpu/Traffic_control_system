from abc import ABC, abstractmethod
from app_logger import logger

class TrafficSignal(ABC):
    """
    Abstract base class for different types of traffic signals.
    """

    def __init__(self, vehicle_count: int) -> None:
        """
        Initializes the TrafficSignal with the given vehicle count.

        :param vehicle_count: Number of vehicles at the signal
        """
        self._vehicle_count = vehicle_count
        logger.info(f"Traffic Signal Created with vechile count = {vehicle_count}")

    @abstractmethod
    def green_time(self) -> int:
        """
        Calculates and returns the green signal time based on traffic conditions.

        :return: Green signal duration in seconds
        """
        pass

    @abstractmethod
    def signal_type(self) -> str:
        """
        Returns the type/name of the traffic signal.

        :return: Signal type as a string
        """
        pass

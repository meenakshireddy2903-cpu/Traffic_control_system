from app_logger import logger

class SignalController:
    """
    Controls the operation of different traffic signals.
    """

    def operate(self, signal: object) -> None:
        """
        Operates the given traffic signal by calculating and logging
        the green signal duration.

        :param signal: An object representing a traffic signal
        :return: None
        """
        logger.info(f"SignalController started for {signal.signal_type()}")
        time = signal.green_time()
        logger.info(f"{signal.signal_type()} ---> Green for {time} seconds")
        logger.info("SignalController operation completed")

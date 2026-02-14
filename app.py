"""
Main application file to run the Traffic Control System simulation.
This module initializes signals and controls their operation.
"""

from signals.city_signal import CitySignal
from signals.highway_signal import HighwaySignal
from controller.controller import SignalController
from app_logger import logger

logger.info("Traffic Simulation Started")
controller: SignalController = SignalController()

city_vehicle: int = int(input("Enter number of vehicle for City: "))
highway_vehicle: int = int(input("Enter number of vechicle for Highway: "))

citySignal: CitySignal = CitySignal(city_vehicle)
highwaySignal: HighwaySignal = HighwaySignal(highway_vehicle)

controller.operate(citySignal)
controller.operate(highwaySignal)
logger.info("Simulation Completed")

citySignal = CitySignal(90)
highwaySignal = HighwaySignal(100)

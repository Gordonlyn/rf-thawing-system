"""Control-logic simulation for the RF thawing drawer.

There is no hardware here: temperature and humidity are random numbers.
Based on the listing in the appendix of the 2023 project report.
"""

import random
import time

STOP_TEMPERATURE = -4  # degrees Celsius
STOP_HUMIDITY = 30     # percent


class Relay:
    def __init__(self, power):
        self.power = power


class IntelligentTuningUnit:
    """Picks one of three relays, each standing for an output power level."""

    def __init__(self):
        self.relays = [Relay(power=100), Relay(power=80), Relay(power=60)]

    def tune(self, temperature, humidity):
        if temperature < 0:
            return self.relays[0]
        elif humidity > 50:
            return self.relays[1]
        else:
            return self.relays[2]


class Freezer:
    def __init__(self, compartment_count):
        self.compartments = {
            i: {'thawing': False, 'target_time': None, 'door_closed': True,
                'rf_sensor_enabled': False, 'temperature': 0, 'humidity': 0}
            for i in range(1, compartment_count + 1)
        }
        self.intelligent_tuning_unit = IntelligentTuningUnit()

    def start_thawing(self, compartment, target_time):
        # RF output is only allowed while the drawer is closed.
        state = self.compartments[compartment]
        if not state['thawing'] and state['door_closed']:
            state['thawing'] = True
            state['target_time'] = target_time
            state['rf_sensor_enabled'] = True
            self.thawing_process(compartment)

    def stop_thawing(self, compartment):
        state = self.compartments[compartment]
        if state['thawing']:
            state['thawing'] = False
            state['rf_sensor_enabled'] = False
            self.send_notification(compartment, "thawing finished")
            self.play_sound(compartment, "finished tone")

    def thawing_process(self, compartment):
        state = self.compartments[compartment]
        while state['thawing']:
            if time.time() >= state['target_time']:
                self.stop_thawing(compartment)
            else:
                print(f"Compartment {compartment}: thawing...")
                self.control_rf_power(compartment)
                time.sleep(1)

    def send_notification(self, compartment, message):
        print(f"Compartment {compartment}: phone notification: {message}")

    def play_sound(self, compartment, sound):
        print(f"Compartment {compartment}: sound: {sound}")

    def control_rf_power(self, compartment):
        # Random numbers stand in for the sensors.
        temperature = random.uniform(-10, 10)
        humidity = random.uniform(20, 80)
        state = self.compartments[compartment]
        state['temperature'] = temperature
        state['humidity'] = humidity

        relay = self.intelligent_tuning_unit.tune(temperature, humidity)
        print(f"Compartment {compartment}: output power {relay.power}")

        # Stop condition as written in the report.
        if temperature <= STOP_TEMPERATURE and humidity >= STOP_HUMIDITY:
            self.stop_thawing(compartment)


if __name__ == "__main__":
    freezer = Freezer(compartment_count=3)
    compartment = int(input("Compartment to thaw (1, 2 or 3): "))
    seconds = float(input("Maximum thawing time in seconds: "))
    freezer.start_thawing(compartment, time.time() + seconds)

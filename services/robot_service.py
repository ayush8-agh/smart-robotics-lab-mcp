import random
import time

class RobotService:

    def __init__(self):

        self.running = False

        self.start_time = time.time()

    def get_battery(self):

        return random.randint(50,100)

    def get_temperature(self):

        return random.randint(25,45)

    def get_camera_status(self):

        return True

    def get_motor_speed(self):

        if self.running:
            return random.randint(20,80)

        return 0

    def get_sensor_data(self):

        return {
            "distance_cm": random.randint(10,200),
            "humidity": random.randint(30,70),
            "light": random.randint(0,100)
        }

    def start_robot(self):

        self.running = True

        return "Robot Started"

    def stop_robot(self):

        self.running = False

        return "Robot Stopped"

    def get_robot_health(self):

        battery = self.get_battery()

        temp = self.get_temperature()

        health = "Healthy"

        if battery < 20:
            health = "Low Battery"

        if temp > 42:
            health = "Overheating"

        return {
            "health": health,
            "battery": battery,
            "temperature": temp
        }

robot = RobotService()
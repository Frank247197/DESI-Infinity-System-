"""ATLAS Robotics Lab - PID Controller (v6.2.0)."""
VERSION = "6.2.0"

class PIDController:
    def __init__(self, kp: float, ki: float, kd: float) -> None:
        self.kp, self.ki, self.kd = kp, ki, kd
        self.integral = 0.0
        self.prev_error = 0.0

    def calculate(self, setpoint: float, current_value: float, dt: float) -> float:
        error = setpoint - current_value
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt if dt > 0 else 0.0
        self.prev_error = error
        
        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
        return round(output, 4)

def self_test() -> bool:
    pid = PIDController(1.0, 0.1, 0.05)
    assert pid.calculate(10.0, 8.0, 1.0) == 2.2 # P=2, I=0.2, D=0
    print("pid_controller: OK")
    return True

if __name__ == "__main__": self_test()

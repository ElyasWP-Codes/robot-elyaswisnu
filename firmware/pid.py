class PID:
    def __init__(self, kp, ki, kd, limit=float("inf")):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.limit = limit
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        integral = self.integral + error * dt
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / dt
        self.prev_error = error
        output = (self.kp * error + self.ki * integral
                  + self.kd * derivative)
        # integral hanya disimpan jika belum jenuh,
        # atau jika error membantu keluar dari kejenuhan
        if abs(output) <= self.limit or output * error < 0:
            self.integral = integral
        return max(-self.limit, min(self.limit, output))

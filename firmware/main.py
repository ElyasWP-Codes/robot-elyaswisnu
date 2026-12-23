from pid import PID

pid = PID(kp=1.2, ki=0.8, kd=0.01)
speed, dt = 0.0, 0.05
for step in range(100):
    u = pid.update(100.0, speed, dt)
    speed += (u - speed) * dt / 0.5
    if step % 10 == 0:
        print(f"t={step * dt:.2f}s speed={speed:.1f} u={u:.1f}")
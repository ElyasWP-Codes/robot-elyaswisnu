from pid import PID


def test_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(10.0, 4.0, 0.1) == 12.0


def test_integral():
    pid = PID(kp=0.0, ki=1.0, kd=0.0)
    assert pid.update(1.0, 0.0, 0.5) == 0.5
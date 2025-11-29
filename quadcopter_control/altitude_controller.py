import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from actuator_msgs.msg import Actuators

class AltitudeController(Node):
    def __init__(self):
        super().__init__('altitude_controller')

        self.declare_parameter('target_altitude', 1.5)
        self.declare_parameter('hover_speed', 700.0)
        self.declare_parameter('Kp', 150.0)
        self.declare_parameter('Ki', 0.0)
        self.declare_parameter('Kd', 40.0)

        self.h_ref = self.get_parameter('target_altitude').value
        self.hover_speed = self.get_parameter('hover_speed').value
        self.Kp = self.get_parameter('Kp').value
        self.Ki = self.get_parameter('Ki').value
        self.Kd = self.get_parameter('Kd').value

        self.alt_sub = self.create_subscription(
            Float64,
            '/x3/altitude',
            self.alt_cb,
            10,
        )

        self.motor_pub = self.create_publisher(
            Actuators,
            '/X3/gazebo/command/motor_speed',
            10,
        )

        self.h = None
        self.e_int = 0.0
        self.e_prev = 0.0
        self.last_t = self.get_clock().now()

        self.timer = self.create_timer(0.02, self.control_step)  # 50 Hz

    def alt_cb(self, msg: Float64):
        self.h = msg.data

    def control_step(self):
        if self.h is None:
            return

        now = self.get_clock().now()
        dt = (now - self.last_t).nanoseconds / 1e9
        if dt <= 0:
            return
        self.last_t = now

        e = self.h_ref - self.h
        self.e_int += e * dt
        e_der = (e - self.e_prev) / dt
        self.e_prev = e

        u = self.Kp * e + self.Ki * self.e_int + self.Kd * e_der

        # clamp u and speed
        u = max(-20.0, min(u, 20.0))
        speed = self.hover_speed + u
        speed = max(0.0, min(speed, 2000.0))

        msg = Actuators()
        msg.velocity = [speed, speed, speed, speed]

        self.motor_pub.publish(msg)

        self.get_logger().info(
            f'h={self.h:.2f} ref={self.h_ref:.2f} e={e:.2f} speed={speed:.1f}'
        )

def main():
    rclpy.init()
    node = AltitudeController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

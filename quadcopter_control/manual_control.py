import rclpy
from rclpy.node import Node
from actuator_msgs.msg import Actuators


class ManualControl(Node):
    def __init__(self):
        super().__init__("manual_control")

        # Publisher to cmd_vel topic
        self.publisher = self.create_publisher(Actuators, "/X3/gazebo/command/motor_speed", 10)

        # Timer to publish commands at regular intervals
        timer_period = 0.1  # seconds
        self.timer = self.create_timer(timer_period, self.publish_command)

    def publish_command(self, velocity=[700.0, 700.0, 700.0, 700.0]):
        msg = Actuators()
        msg.velocity = velocity

        self.publisher.publish(msg)
        self.get_logger().info("Published command: " + str(msg))


def main(args=None):
    rclpy.init(args=args)
    manual_control = ManualControl()

    rclpy.spin(manual_control)

    # Destroy the node explicitly
    manual_control.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

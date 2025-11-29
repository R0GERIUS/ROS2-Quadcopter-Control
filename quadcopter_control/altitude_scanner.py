import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseArray
from std_msgs.msg import Float64


class AltitudeScanner(Node):
    def __init__(self):
        super().__init__("altitude_scanner")

        self.declare_parameter('x3_index', 0)
        self.x3_index = self.get_parameter('x3_index').value

        # Subscriber
        self.subscription = self.create_subscription(
            PoseArray,
            "/world/quadcopter/dynamic_pose/info",
            self.cb_altitude,
            10,
        )

        # Publisher
        self.pub = self.create_publisher(Float64, "/x3/altitude", 10)

    def cb_altitude(self, msg: PoseArray):
        if self.x3_index >= len(msg.poses):
            self.get_logger().warn(
                f'x3_index={self.x3_index} out of range (len={len(msg.poses)})'
            )
            return

        pose = msg.poses[self.x3_index]
        height = pose.position.z

        out = Float64()
        out.data = height
        self.pub.publish(out)

        self.get_logger().info(f'Altitude: {height:.2f} m')


def main(args=None):
    rclpy.init(args=args)

    altitude_scanner = AltitudeScanner()

    rclpy.spin(altitude_scanner)

    # Destroy the node explicitly
    altitude_scanner.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

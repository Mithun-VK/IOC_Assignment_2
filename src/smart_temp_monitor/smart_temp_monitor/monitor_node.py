import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')

        # Declare and get parameter for threshold
        self.declare_parameter('high_temp_threshold', 35.0)
        self.high_temp_threshold = self.get_parameter('high_temp_threshold').get_parameter_value().double_value

        self.subscription = self.create_subscription(
            Float32,
            'temperature',
            self.callback,
            10
        )
        self.get_logger().info(f'🖥️ Monitor Node started (High Temp Threshold: {self.high_temp_threshold} °C)')

    def callback(self, msg):
        temp = msg.data
        if temp > self.high_temp_threshold:
            self.get_logger().warn(f'🔥 High temperature: {temp:.2f} °C')
        else:
            self.get_logger().info(f'✅ Temperature OK: {temp:.2f} °C')


def main(args=None):
    rclpy.init(args=args)
    try:
        node = MonitorNode()
        rclpy.spin(node)
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

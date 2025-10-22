import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription = self.create_subscription(Float32, 'temperature', self.callback, 10)
        self.get_logger().info('🖥️ Monitor Node started')

    def callback(self, msg):
        temp = msg.data
        if temp > 35.0:
            self.get_logger().warn(f'🔥 High temperature: {temp:.2f} °C')
        else:
            self.get_logger().info(f'Temperature OK: {temp:.2f} °C')

def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

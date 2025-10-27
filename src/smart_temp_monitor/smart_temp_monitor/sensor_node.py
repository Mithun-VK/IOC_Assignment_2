import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class SensorNode(Node):
    def __init__(self):
        super().__init__('sensor_node')
        self.declare_parameter('publish_interval', 1.0)
        interval = self.get_parameter('publish_interval').get_parameter_value().double_value
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        self.timer = self.create_timer(interval, self.publish_temperature)
        self.get_logger().info(f'🌡️ Temperature Sensor Node started, publishing every {interval}s')
        self.min_temp = float('inf')
        self.max_temp = float('-inf')

    def publish_temperature(self):
        temp = random.uniform(20.0, 40.0)
        self.min_temp = min(self.min_temp, temp)
        self.max_temp = max(self.max_temp, temp)
        msg = Float32()
        msg.data = temp
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published temperature: {temp:.2f} °C (min: {self.min_temp:.2f}, max: {self.max_temp:.2f})')

def main(args=None):
    rclpy.init(args=args)
    try:
        node = SensorNode()
        rclpy.spin(node)
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

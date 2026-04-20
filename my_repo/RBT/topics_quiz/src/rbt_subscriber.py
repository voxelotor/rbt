import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class ScanSubscriber(Node):
    def _init_(self):
        super()._init_('scan_subscriber')
        
        # Create the subscription
        # Topic: /scan, Message Type: LaserScan, Callback: self.listener_callback, QoS: 10
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        # The 'ranges' array contains the distance measurements
        # Usually, the middle of the array is directly in front of the robot
        front_index = len(msg.ranges) // 2
        scan_range = msg.ranges[front_index]
        
        self.get_logger().info(f'Distance at front: {scan_range:.2f} meters')

def main(args=None):
    rclpy.init(args=args)
    scan_subscriber = ScanSubscriber()
    
    try:
        rclpy.spin(scan_subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        scan_subscriber.destroy_node()
        rclpy.shutdown()

if _name_ == '_main_':
    main()

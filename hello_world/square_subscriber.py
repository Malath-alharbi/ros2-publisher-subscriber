import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SquareSubscriber(Node):

    def __init__(self):
        super().__init__('square_subscriber')

        self.subscription = self.create_subscription(
            Twist,
            '/robot_cmd',
            self.receive_command,
            10
        )

        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

    def receive_command(self, msg):
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = SquareSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

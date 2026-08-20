import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SquarePublisher(Node):

    def __init__(self):
        super().__init__('square_publisher')

        self.publisher = self.create_publisher(
            Twist,
            '/robot_cmd',
            10
        )

        self.timer = self.create_timer(
            0.1,
            self.publish_command
        )

        self.start_time = self.get_clock().now()
        self.side_time = 3.0
        self.turn_time = 1.57

        self.state = 0
        self.count = 0

    def publish_command(self):

        elapsed = (
            self.get_clock().now() - self.start_time
        ).nanoseconds / 1e9

        msg = Twist()

        if self.state % 2 == 0:
            # Move forward
            msg.linear.x = 1.0

            if elapsed >= self.side_time:
                self.state += 1
                self.start_time = self.get_clock().now()

        else:
            # Turn
            msg.angular.z = 1.0

            if elapsed >= self.turn_time:
                self.state += 1
                self.start_time = self.get_clock().now()

        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = SquarePublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()



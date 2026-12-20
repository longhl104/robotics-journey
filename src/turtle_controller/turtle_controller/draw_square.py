import math

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class DrawSquare(Node):
    """Publish Twist commands so turtle1 drives a closed square."""

    def __init__(self):
        super().__init__('draw_square')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.timer_period = 0.1
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        # Turtlesim only uses linear.x (forward) and angular.z (turn).
        self.linear_speed = 1.0
        self.angular_speed = 1.0
        self.side_length = 2.0

        self.side_duration = self.side_length / self.linear_speed
        self.turn_duration = (math.pi / 2.0) / self.angular_speed

        self.state = 'forward'
        self.sides_done = 0
        self.elapsed = 0.0
        self.finished = False

        self.get_logger().info(
            'Drawing a square with side length %.2f.' % self.side_length
        )

    def timer_callback(self):
        msg = Twist()

        if self.finished:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
        elif self.state == 'forward':
            msg.linear.x = self.linear_speed
            msg.angular.z = 0.0
            self.elapsed += self.timer_period
            if self.elapsed >= self.side_duration:
                self.sides_done += 1
                self.elapsed = 0.0
                if self.sides_done == 4:
                    self.finished = True
                    self.get_logger().info('Square complete. Turtle stopped.')
                else:
                    self.state = 'turn'
        else:
            msg.linear.x = 0.0
            msg.angular.z = self.angular_speed
            self.elapsed += self.timer_period
            if self.elapsed >= self.turn_duration:
                self.state = 'forward'
                self.elapsed = 0.0

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    draw_square = DrawSquare()
    rclpy.spin(draw_square)
    draw_square.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

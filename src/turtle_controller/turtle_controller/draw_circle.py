import math
import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class DrawCircle(Node):
    """Publish Twist commands so turtle1 drives a closed circle."""

    def __init__(self):
        super().__init__('draw_circle')
        # create publisher to /turtle1/cmd_vel
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        # create timer that calls timer_callback
        self.timer_period = 0.1
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        # store speeds, duration, elapsed time
        self.linear_speed = 1.0
        self.angular_speed = 0.25
        self.duration = 2.0 * math.pi / self.angular_speed
        self.elapsed = 0.0
        self.finished = False

        self.get_logger().info(
            'Drawing a circle for %.2f seconds (radius %.2f).'
            % (self.duration, self.linear_speed / self.angular_speed)
        )

    def timer_callback(self):
        msg = Twist()
        # if still drawing: set linear.x and angular.z, increase elapsed
        if self.elapsed < self.duration:
            msg.linear.x = self.linear_speed
            msg.angular.z = self.angular_speed
            self.elapsed += self.timer_period
        # else: set both speeds to 0.0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            if not self.finished:
                self.finished = True
                self.get_logger().info('Circle complete. Turtle stopped.')    # publish msg
        
        self.publisher_.publish(msg)


def main(args=None):
    # same pattern as py_pubsub
    rclpy.init(args=args)
    draw_circle = DrawCircle()
    rclpy.spin(draw_circle)
    draw_circle.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
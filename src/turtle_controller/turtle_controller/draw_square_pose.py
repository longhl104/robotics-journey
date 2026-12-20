import math

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from turtlesim.msg import Pose


class DrawSquarePose(Node):
    """Drive a square by watching /turtle1/pose instead of elapsed time."""

    def __init__(self):
        super().__init__('draw_square_pose')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscriber_ = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10
        )

        self.timer_period = 0.05
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        self.linear_speed = 1.0
        self.angular_speed = 1.0
        self.side_length = 2.0
        self.distance_tolerance = 0.02
        self.angle_tolerance = 0.02

        self.state = 'forward'
        self.sides_done = 0
        self.finished = False
        self.pose = None

        self.side_started = False
        self.turn_started = False
        self.side_start_x = 0.0
        self.side_start_y = 0.0
        self.target_theta = 0.0

        self.get_logger().info(
            'Drawing a pose-based square with side length %.2f.' % self.side_length
        )

    def pose_callback(self, msg):
        self.pose = msg

    def normalize_angle(self, angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    def timer_callback(self):
        msg = Twist()

        if self.pose is None:
            self.publisher_.publish(msg)
            return

        if self.finished:
            self.publisher_.publish(msg)
            return

        if self.state == 'forward':
            if not self.side_started:
                self.side_start_x = self.pose.x
                self.side_start_y = self.pose.y
                self.side_started = True

            dx = self.pose.x - self.side_start_x
            dy = self.pose.y - self.side_start_y
            distance = math.sqrt(dx * dx + dy * dy)

            if distance >= self.side_length - self.distance_tolerance:
                self.sides_done += 1
                self.side_started = False
                if self.sides_done == 4:
                    self.finished = True
                    self.get_logger().info('Square complete. Turtle stopped.')
                else:
                    self.state = 'turn'
                    self.turn_started = False
            else:
                msg.linear.x = self.linear_speed
                msg.angular.z = 0.0
        else:
            if not self.turn_started:
                self.target_theta = self.normalize_angle(
                    self.pose.theta + math.pi / 2.0
                )
                self.turn_started = True

            error = self.normalize_angle(self.target_theta - self.pose.theta)
            if abs(error) <= self.angle_tolerance:
                self.state = 'forward'
                self.turn_started = False
            else:
                msg.linear.x = 0.0
                msg.angular.z = self.angular_speed if error > 0.0 else -self.angular_speed

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DrawSquarePose()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

"""Transform turtle3 PointStamped messages into the turtle1 frame."""

from geometry_msgs.msg import PointStamped

import rclpy
import rclpy.duration
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
import rclpy.time

from tf2_geometry_msgs import do_transform_point
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener


class PointListener(Node):
    """Look up turtle1 from the stamped world point and log the result."""

    def __init__(self):
        super().__init__('turtle_tf2_point_listener')

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.subscription = self.create_subscription(
            PointStamped,
            'turtle3/turtle_point_stamped',
            self.handle_point,
            10)

    def handle_point(self, msg):
        stamp = rclpy.time.Time.from_msg(msg.header.stamp)
        try:
            transform = self.tf_buffer.lookup_transform(
                'turtle1',
                msg.header.frame_id,
                stamp,
                rclpy.duration.Duration(seconds=0.05))
        except TransformException as ex:
            self.get_logger().info(
                f'Could not transform {msg.header.frame_id} to turtle1: {ex}')
            return

        point_out = do_transform_point(msg, transform)
        self.get_logger().info(
            f'turtle3 in turtle1 frame: x={point_out.point.x} '
            f'y={point_out.point.y} z={point_out.point.z}')


def main(args=None):
    rclpy.init(args=args)
    node = PointListener()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'learning_tf2_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Duy Long Nguyen',
    maintainer_email='longlunglay1998@gmail.com',
    description='Learning tf2 with rclpy',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'static_tf2_broadcaster = learning_tf2_py.static_tf2_broadcaster:main',
            'dynamic_tf2_broadcaster = learning_tf2_py.dynamic_tf2_broadcaster:main',
            'turtle_tf2_listener = learning_tf2_py.turtle_tf2_listener:main',
            'fixed_frame_tf2_broadcaster = learning_tf2_py.fixed_frame_tf2_broadcaster:main',
            'dynamic_frame_tf2_broadcaster = learning_tf2_py.dynamic_frame_tf2_broadcaster:main',
            'turtle_tf2_time_travel_listener = learning_tf2_py.turtle_tf2_time_travel_listener:main',
            'turtle_tf2_listener_debug = learning_tf2_py.turtle_tf2_listener_debug:main',
            'quaternion_fundamentals = learning_tf2_py.quaternion_fundamentals:main',
            'turtle_tf2_message_broadcaster = learning_tf2_py.turtle_tf2_message_broadcaster:main',
            'turtle_tf2_point_listener = learning_tf2_py.turtle_tf2_point_listener:main',
        ],
    },
)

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
        ],
    },
)

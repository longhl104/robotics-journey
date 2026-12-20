from setuptools import find_packages, setup

package_name = 'turtle_controller'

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
    description='Publish Twist commands so turtlesim draws a circle',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'draw_circle = turtle_controller.draw_circle:main',
            'draw_square = turtle_controller.draw_square:main',
            'draw_square_pose = turtle_controller.draw_square_pose:main',
        ],
    },
)

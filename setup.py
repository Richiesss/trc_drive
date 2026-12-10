from glob import glob

from setuptools import find_packages, setup

package_name = 'trc_drive'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', ['config/teleop.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ryo Shimano',
    maintainer_email='richiesss@users.noreply.github.com',
    description='走行モード管理・テレオペ・駆動指令の選択（/cmd_vel の送り手）',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'cmd_selector_node = trc_drive.cmd_selector_node:main',
            'drive_mode_node = trc_drive.drive_mode_node:main',
        ],
    },
)

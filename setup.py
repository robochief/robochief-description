import os
from glob import glob

from setuptools import setup

package_name = 'robochief_description'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/robochief.xacro')),
        (os.path.join('share', package_name, 'urdf', 'functions'), glob('urdf/functions/*')),
        (os.path.join('share', package_name, 'urdf', 'parts'), glob('urdf/parts/*')),
        (os.path.join('share', package_name, 'urdf', 'meshes', 'base'),
            glob('urdf/meshes/base/*.obj') + glob('urdf/meshes/base/*.mtl')
            + glob('urdf/meshes/base/*.dae') + glob('urdf/meshes/base/*.stl')
            + glob('urdf/meshes/base/*.png')),
        (os.path.join('share', package_name, 'urdf', 'meshes', 'wheels'),
            glob('urdf/meshes/wheels/*.obj') + glob('urdf/meshes/wheels/*.mtl')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    url='https://github.com/robochief/robochief-description',
    maintainer='robochief team',
    maintainer_email='karol.roesner.98@gmail.com',
    description='URDF/Xacro description package for the Robochief robot',
    license='TODO',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)

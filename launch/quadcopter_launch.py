from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # World fájl (ha máshol van, indításkor át tudod adni)
    world_arg = DeclareLaunchArgument(
        "world",
        default_value="quadcopter.sdf",
        description="Gazebo world file to load",
    )

    world = LaunchConfiguration("world")

    # 1) Gazebo Harmonic indítása az X3 quadcopter worlddel
    gz_sim = ExecuteProcess(
        cmd=["gz", "sim", "-v", "4", world],
        output="screen",
    )

    # 2) ros_gz_bridge: motor_speed + dynamic_pose/info (PoseArray)
    bridge = ExecuteProcess(
        cmd=[
            "ros2",
            "run",
            "ros_gz_bridge",
            "parameter_bridge",
            # motor vezérlés
            "/X3/gazebo/command/motor_speed@actuator_msgs/msg/Actuators@gz.msgs.Actuators",
            # pose-ok a magassághoz
            "/world/quadcopter/dynamic_pose/info@geometry_msgs/msg/PoseArray@gz.msgs.Pose_V",
        ],
        output="screen",
    )

    # 3) Magasság becslése a PoseArray-ből (idx 0 az X3)
    altitude_scanner = Node(
        package="quadcopter_control",
        executable="altitude_scanner",
        name="altitude_scanner",
        output="screen",
        parameters=[
            {
                "x3_index": 0,
            }
        ],
    )

    # 4) Magasság szabályozó (PID) -> motor_speed
    altitude_controller = Node(
        package="quadcopter_control",
        executable="altitude_controller",
        name="altitude_controller",
        output="screen",
        parameters=[
            {
                "target_altitude": 1.5,  # célmagasság (m)
                "hover_speed": 660.0,    # lebegési motor_speed kiindulásnak
                "Kp": 100.0,
                "Ki": 0.0,
                "Kd": 40.0,
            }
        ],
    )

    return LaunchDescription(
        [
            world_arg,
            gz_sim,
            bridge,
            altitude_scanner,
            altitude_controller,
        ]
    )

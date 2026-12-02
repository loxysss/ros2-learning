import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    action_declear_starup_rqt = launch.actions.DeclareLaunchArgument(
            'starup_rqt',default_value="False"
        )
    starup_rqt = launch.substitutions.LaunchConfiguration(
            'starup_rqt'
        )


    
    # 动作 1-包含其他launch
    multisim_launch_py = [get_package_share_directory('turtlesim'),'/launch','/multisim.launch.py']
    action_include_launch = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            multisim_launch_py
        )
    )
    # 动作 2-打印数据
    action_log_info = launch.actions.LogInfo(msg=str(multisim_launch_py))

    # 动作 3-执行进程，其实是执行命令行，  ros2 run xxxx
    action_topic_list = launch.actions.ExecuteProcess(
        condition = launch.conditions.IfCondition(starup_rqt),
        cmd=['rqt']
    )

    # 动作 4-组织动作成组，把多个动作放到一组
    action_group = launch.actions.GroupAction([
        # 动作 5-定时器
        launch.actions.TimerAction(period=2.0,actions=[action_include_launch]),
        launch.actions.TimerAction(period=4.0,actions=[action_topic_list])
    ])


    return launch.LaunchDescription([
        # actions动作
        action_declear_starup_rqt,
        action_log_info,
        action_group
    ])
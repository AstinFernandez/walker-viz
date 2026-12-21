# walker-viz: launch files and Fast DDS config

## What changed

| File | Change |
|---|---|
| `viz.launch.py` | New. Runs inside the Docker container and starts `robot_state_publisher`, `relay.py` and `finger_map.py`. |
| `viz2.launch.py` | New. Runs on the laptop and starts `rviz2` with the Fast DDS profile. |
| `fastdds.xml` | Removed from Git. 
| `fastdds.example.xml` | New. A copy of the profile with placeholders instead of addresses. |

## Setup

1. Create your local profile, then replace every placeholder with a real IP:

   ```bash
   cp fastdds.example.xml fastdds.xml
   ```

2. Keep `fastdds.xml` in the same folder as `viz2.launch.py`. It is listed in `.gitignore`.

## Run

**Docker container** (from the repository folder on the host):

```bash
sudo docker run -it --name tg2-rviz --net=host \
  -e FASTRTPS_DEFAULT_PROFILES_FILE=/root/fastdds.xml \
  -v "$PWD/fastdds.xml:/root/fastdds.xml" \
  -v "$PWD/viz.launch.py:/root/viz.launch.py" \
  -v "$PWD/finger_map.py:/root/finger_map.py" \
  walker-viz:vf bash
```

Then, inside the container:

```bash
source /opt/ros/humble/setup.bash
ros2 launch /root/viz.launch.py
```

If the container already exists, start it with `sudo docker start -ai tg2-rviz`.

**RViz** (in the Distrobox `humble` shell). First source the workspace that contains `tiangong2pro_urdf`, then run this from the repository folder:

```bash
ros2 launch ./viz2.launch.py
```

## Demo

| Walker | RViz2 |
|---|---|
| ![Walker, pose 1](Images/live_image_1.jpeg) | ![RViz2, pose 1](Images/Screenshot_1.png) |
| ![Walker, pose 2](Images/live_image_2.jpeg) | ![RViz2, pose 2](Images/Screenshot_2.png) |

## References

- [ROS 2 Humble: creating a launch file](https://docs.ros.org/en/humble/Tutorials/Intermediate/Launch/Creating-Launch-Files.html)
- [docker run](https://docs.docker.com/reference/cli/docker/container/run/)
- [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- [gitignore](https://git-scm.com/docs/gitignore)
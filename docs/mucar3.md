# MuCAR-3

![](resources/mucar.png)

MuCAR-3 is based on a Volkswagen Touareg. The vehicle is fully equipped with drive-by-wire capabilities.

The GOOSE DB contains ROS bags with annotated <span style="color:rgb(114, 52, 161);">**LiDAR point clouds**</span> and annotated images from the <span style="color:rgb(237, 237, 50)">**color and near-infrared prism camera**</span> behind the windshield.

The MuCAR-3 also includes <span style="color:rgb(5, 111, 188);">**4 color cameras**</span> mounted close to the roof LiDAR system, providing a 360° view around the ego vehicle. <span style="color:rgb(252, 4, 4);">**Short-range radar (SRR) and mid-range radar (MRR) sensors**</span> are mounted on the vehicle. A <span style="color:rgb(29, 163, 100)";>**INS/GNSS system**</span> allows for RTK localization accuracy.

# Processed Data

The bag files containing labeled data will have the following topics:

| Topic                                                                   | Type                     | Framerate  |
|-------------------------------------------------------------------------|--------------------------|------------|
|/semantic_segmentation/camera/windshield/nir/image_rect                  | sensor_msgs/Image        |  ≈ 0.2 hz  |
|/semantic_segmentation/camera/windshield/nir/image_rect/instances        | sensor_msgs/Image        |  ≈ 0.2 hz  | 
|/semantic_segmentation/camera/windshield/vis/image_rect_color            | sensor_msgs/Image        |  ≈ 0.2 hz  | 
|/semantic_segmentation/camera/windshield/vis/image_rect_color/instances  | sensor_msgs/Image        |  ≈ 0.2 hz  | 
|/semantic_segmentation/lidar/vls128_roof/velodyne_points                 | sensor_msgs/PointCloud2  |  ≈ 0.2 hz  |  
|/sensor/camera/windshield/nir/camera_info                                | sensor_msgs/CameraInfo   | 10 hz      |
|/sensor/camera/windshield/nir/image_rect                                 | sensor_msgs/Image        | 10 hz      |
|/sensor/camera/windshield/vis/camera_info                                | sensor_msgs/CameraInfo   | 10 hz      |
|/sensor/camera/windshield/vis/image_rect_color                           | sensor_msgs/Image        | 10 hz      |
|/sensor/ins/oxts_rt3000/gps/fix                                          | sensor_msgs/NavSatFix    | 100 hz     | 
|/sensor/lidar/vls128_roof/velodyne_points                                | sensor_msgs/PointCloud2  | 10 hz      |
|/tf                                                                      | tf2_msgs/TFMessage       |            |
|/tf_static                                                               | tf2_msgs/TFMessage       |            |

# Raw Data

!!! note "Raw Data"

    The ROS bag files containing the raw sensor data are coming soon. As of now, the GOOSE-DB only contains the processed data mentioned above.

<!---
We also publish a set of bag files with the raw sensor data.
For most sensors we store ROS messages that carry network packet data as defined in [ethernet_msgs](https://github.com/UniBwTAS/ethernet_bridge/tree/master/ethernet_msgs).
By using the [ethernet bridge for ROS](https://github.com/UniBwTAS/ethernet_bridge/tree/master), we can directly store the compressed ethernet data sent from the sensors and are not tied to the output data from our ROS driver nodes.

All ROS ethernet messages have the topic name `/bus/...`.

The bag files containing the raw sensor data will have the following topics:

| Topic                                                                   | Type                               | Framerate (post processed)  | #Packets per sample        |
|-------------------------------------------------------------------------|------------------------------------|-----------------------------|----------------------------|
|/bus/dspace/can_vehicle/bus_to_host                                      | ethernet_msgs/Packet               | 50 hz                       | ≈ 11                       |
|/bus/oxts/eth_ncom/bus_to_host                                           | ethernet_msgs/Packet               | 100 hz                      | ≈ 10                       |
|/bus/os32_left/imu_packets                                               | ouster_ros/PacketMsg               | 10 hz                       | ≈ 10                       |
|/bus/os32_left/lidar_packets                                             | ouster_ros/PacketMsg               | 10 hz                       | ≈ 60                       |
|/bus/os32_right/imu_packets                                              | ouster_ros/PacketMsg               | 10 hz                       | ≈ 10                       |
|/bus/os32_right/lidar_packets                                            | ouster_ros/PacketMsg               | 10 hz                       | ≈ 60                       |
|/bus/umrr/eth_measurements/bus_to_host                                   | ethernet_msgs/Packet               | 18 hz per radar sensor      | ≈ 2                        |
|/bus/vls128_roof/eth_scan/bus_to_host                                    | ethernet_msgs/Packet               | 10 hz                       | ≈ 570                      |
|/localization/egomotion/odom                                             | nav_msgs/Odometry                  | 50 hz                       |                            |
|/semantic_segmentation/camera/windshield/nir/image_rect                  | sensor_msgs/Image                  |  ≈ 0.2 hz                   |           -                |
|/semantic_segmentation/camera/windshield/nir/image_rect/instances        | sensor_msgs/Image                  |  ≈ 0.2 hz                   |           -                |
|/semantic_segmentation/camera/windshield/vis/image_rect_color            | sensor_msgs/Image                  |  ≈ 0.2 hz                   |           -                |
|/semantic_segmentation/camera/windshield/vis/image_rect_color/instances  | sensor_msgs/Image                  |  ≈ 0.2 hz                   |           -                |
|/semantic_segmentation/lidar/vls128_roof/velodyne_points                 | sensor_msgs/PointCloud2            |  ≈ 0.2 hz                   |           -                |
|/sensor/camera/surround/back/camera_info                                 | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/surround/back/extended_camera_info                        | camera_aravis/ExtendedCameraInfo   | 10 hz                       |           -                |
|/sensor/camera/surround/back/image_raw                                   | sensor_msgs/Image                  | 10 hz                       |           -                |
|/sensor/camera/surround/front/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/surround/front/extended_camera_info                       | camera_aravis/ExtendedCameraInfo   | 10 hz                       |           -                |
|/sensor/camera/surround/front/image_raw                                  | sensor_msgs/Image                  | 10 hz                       |           -                |
|/sensor/camera/surround/left/camera_info                                 | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/surround/left/extended_camera_info                        | camera_aravis/ExtendedCameraInfo   | 10 hz                       |           -                |
|/sensor/camera/surround/left/image_raw                                   | sensor_msgs/Image                  | 10 hz                       |           -                |
|/sensor/camera/surround/right/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/surround/right/extended_camera_info                       | camera_aravis/ExtendedCameraInfo   | 10 hz                       |           -                |
|/sensor/camera/surround/right/image_raw                                  | sensor_msgs/Image                  | 10 hz                       |           -                |
|/sensor/camera/windshield/nir/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/windshield/nir/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/windshield/nir/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/windshield/nir/image_raw                                  | sensor_msgs/Image                  | 10 hz                       |           -                |
|/sensor/camera/windshield/vis/camera_info                                | sensor_msgs/CameraInfo             | 10 hz                       |           -                |
|/sensor/camera/windshield/vis/image_raw                                  | sensor_msgs/Image                  | 10 hz                       |           -                |

The following drivers are used to process the sensor data:

- [tas_radar](https://github.com/UniBwTAS/tas_radar) for the Smartmicro UMRR-96 Type 153 and Smartmicro UMRR-11 Type 132
- [ouster_ros](https://github.com/ouster-lidar/ouster-ros) for the side-facing Ouster OS0 LiDAR scanners
- [io_oxts]() for the Oxford RT3000v3 INS system 
- [UniBwTAS/velodyne](https://github.com/UniBwTAS/velodyne) for the VLS128 LiDAR scanner

For more details on using the raw data recordings, please visit the [GitHub repository with the GOOSE API for the TAS dataset](https://github.com/UnibwTAS/goose_api_tas).
--->

# TF

The complete TF tree of the MuCAR-3 is available as a [Graphviz .dot file for download](resources/mucar3_tf/mucar3_tf.dot).
This can be viewed within the [rqt_tf_tree](http://wiki.ros.org/rqt_tf_tree) plugin. 
In the following section, we will present subtrees of the MuCAR-3 TF to explain important aspects of it.

**the VLS128 LiDAR is parent to most sensors**

![](resources/mucar3_tf/vls128_parent_to_sensors.svg)

All side-facing LiDAR sensors, radar sensors and most camera sensors (except the roof thermal infrared camera) are calibrated in relation to the VLS128 roof LiDAR sensor. 
So the MuCAR-3 TF tree has these sensors as children of the VLS128 LiDAR's frame.

**base_link is the tree root** 

![](resources/mucar3_tf/robot_frames.svg)

Having the `base_link` as root frame in the TF tree violates the convention specified in [ROS REP 105](https://www.ros.org/reps/rep-0105.html). 
We prefer the frame name `utm` over `map` to clarify that these are UTM coordinates. 
Our dead reckoning is done in the chassis-fixed `vehicle/rear_axis` frame, which serves as intermediate frame between `odom` and the root frame `base_link`. 
The `utm` frame is published based on the data from our INS system.

This TF tree structure allows for multiple `odom` frames at the same time (e.g. wheel odometry and visual odometry), which can be interesting for egomotion research.

# Calibration

Extrinsic calibration between camera and the roof LiDAR scanner has been performed and can be read via the static transforms provided by TF. 
This fork of the [velo2cam_calibration](https://github.com/UniBwTAS/velo2cam_calibration) ROS package was used for the extrinsic calibration. 
The calibration board uses checkerboard corners to improve the AprilTag detection as described in [[1](#references)]. 
The [apriltags_tas](https://github.com/UniBwTAS/apriltags_tas) ROS package is publicly available.

The side-facing LiDAR scanners were not extrinsicly calibrated. 
Instead the position on the ego vehicle was determined using a handheld 3D scanner.

Intrinsic calibration of the cameras are published via `camera_info` topics.

The camera parameters for all cameras mounted on the MuCAR-3 are also available in a OpenCV format ([conversion was done using Yoayu Hu's script](http://www.huyaoyu.com/technical/2018/06/23/convert-results-from-ros-camera_calibration-into-format-used-by-opencv.html)). All files are available here for direct use:

| camera name | ROS compatible file formats | OpenCV compatible file formats |
|-------------|-----------------------------|--------------------------------|
| windshield_vis |  [.yaml](resources/camera_parameters/mucar3/windshield_vis.yaml), [.ini](resources/camera_parameters/mucar3/windshield_vis.ini) | [K](resources/camera_parameters/mucar3/windshield_vis_K.dat), [P](resources/camera_parameters/mucar3/windshield_vis_P.dat), [R](resources/camera_parameters/mucar3/windshield_vis_R.dat), [distortion](resources/camera_parameters/mucar3/windshield_vis_dist.dat) |
| windshield_nir |  [.yaml](resources/camera_parameters/mucar3/windshield_nir.yaml), [.ini](resources/camera_parameters/mucar3/windshield_nir.ini) | [K](resources/camera_parameters/mucar3/windshield_nir_K.dat), [P](resources/camera_parameters/mucar3/windshield_nir_P.dat), [R](resources/camera_parameters/mucar3/windshield_nir_R.dat), [distortion](resources/camera_parameters/mucar3/windshield_nir_dist.dat) |
| surround_front |  [.yaml](resources/camera_parameters/mucar3/surround_front.yaml), [.ini](resources/camera_parameters/mucar3/surround_front.ini) | [K](resources/camera_parameters/mucar3/surround_front_K.dat), [P](resources/camera_parameters/mucar3/surround_front_P.dat), [R](resources/camera_parameters/mucar3/surround_front_R.dat), [distortion](resources/camera_parameters/mucar3/surround_front_dist.dat) |
| surround_right |  [.yaml](resources/camera_parameters/mucar3/surround_right.yaml), [.ini](resources/camera_parameters/mucar3/surround_right.ini) | [K](resources/camera_parameters/mucar3/surround_right_K.dat), [P](resources/camera_parameters/mucar3/surround_right_P.dat), [R](resources/camera_parameters/mucar3/surround_right_R.dat), [distortion](resources/camera_parameters/mucar3/surround_right_dist.dat) |
| surround_back |  [.yaml](resources/camera_parameters/mucar3/surround_back.yaml), [.ini](resources/camera_parameters/mucar3/surround_back.ini) | [K](resources/camera_parameters/mucar3/surround_back_K.dat), [P](resources/camera_parameters/mucar3/surround_back_P.dat), [R](resources/camera_parameters/mucar3/surround_back_R.dat), [distortion](resources/camera_parameters/mucar3/surround_back_dist.dat) |
| surround_left |  [.yaml](resources/camera_parameters/mucar3/surround_left.yaml), [.ini](resources/camera_parameters/mucar3/surround_left.ini) | [K](resources/camera_parameters/mucar3/surround_left_K.dat), [P](resources/camera_parameters/mucar3/surround_left_P.dat), [R](resources/camera_parameters/mucar3/surround_left_R.dat), [distortion](resources/camera_parameters/mucar3/surround_left_dist.dat) |
| roof_ir |  [.yaml](resources/camera_parameters/mucar3/roof_ir.yaml), [.ini](resources/camera_parameters/mucar3/roof_ir.ini) | [K](resources/camera_parameters/mucar3/roof_ir_K.dat), [P](resources/camera_parameters/mucar3/roof_ir_P.dat), [R](resources/camera_parameters/mucar3/roof_ir_R.dat), [distortion](resources/camera_parameters/mucar3/roof_ir_dist.dat) |
| marveye_left |  [.yaml](resources/camera_parameters/mucar3/marveye_left.yaml), [.ini](resources/camera_parameters/mucar3/marveye_left.ini) | [K](resources/camera_parameters/mucar3/marveye_left_K.dat), [P](resources/camera_parameters/mucar3/marveye_left_P.dat), [R](resources/camera_parameters/mucar3/marveye_left_R.dat), [distortion](resources/camera_parameters/mucar3/marveye_left_dist.dat) |

## References

1. <a name="apriltag2020"></a>Jan Kallwies, Bianca Forkel, and Hans-Joachim Wuensche. "Determining and Improving the Localization Accuracy of AprilTag Detection" International Conference on Robotics and Automation (ICRA 2020)

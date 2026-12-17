# 3D Semantic Segmentation

<img src="../resources/competitions/3d-semseg-logo.gif" alt="My Logo" style="width:250px; height:250px; border-radius:50%;">

The GOOSE 3D Semantic Segmentation Challenge was a competition hosted in conjunction with the [Workshop on Field Robotics](https://norlab-ulaval.github.io/workshop_field_robotics_icra2025/) at ICRA 2025 in Atlanta, USA. 
The challenge is based on the annotated point cloud data of unstructured outdoor environments found in the GOOSE and GOOSE-Ex datasets. 

Participants were tasked with developing and testing models for 3D Semantic Segmentation of LiDAR point clouds taken from three different robotic platforms. 
The teams with the best-performing models were awarded prizes and the opportunity to present their approach during the poster session of the Workshop on Field Robotics at ICRA 2025.

The classes are grouped into 9 superclasses for the purpose of this competition.
The superclasses are 
`other` <span style="display:inline-block;width:1em;height:1em;background:#A9A9A9;border:1px solid #000;"></span>, 
`artifical_structures` <span style="display:inline-block;width:1em;height:1em;background:#DE88DE;border:1px solid #000;"></span>, 
`artificial_ground` <span style="display:inline-block;width:1em;height:1em;background:#EBFF3B;border:1px solid #000;"></span>, 
`natural_ground` <span style="display:inline-block;width:1em;height:1em;background:#A1887F;border:1px solid #000;"></span>,
`obstacle` <span style="display:inline-block;width:1em;height:1em;background:#FFC107;border:1px solid #000;"></span>,
`vehicle` <span style="display:inline-block;width:1em;height:1em;background:#F44336;border:1px solid #000;"></span>,
`vegetation` <span style="display:inline-block;width:1em;height:1em;background:#4CAF50;border:1px solid #000;"></span>,
`human` <span style="display:inline-block;width:1em;height:1em;background:#8FB0FF;border:1px solid #000;"></span>,
`sky` <span style="display:inline-block;width:1em;height:1em;background:#2196F3;border:1px solid #000;"></span>:

```
category_name,label_key,hex
other,0,#A9A9A9 
artificial_structures,1,#DE88DE
artificial_ground,2,#EBFF3B
natural_ground,3,#A1887F
obstacle,4,#FFC107
vehicle,5,#F44336
vegetation,6,#4CAF50
human,7,#8FB0FF
sky,8,#2196F3
```

![Competition Annotation](../resources/competitions/goose_lidar_competition_annotation_side_by_side.jpg)

This simplifies the semantic segmentation task while still requiring the recognition of relevant surface and object types.

![Robot Setup Comparison](../resources/competitions/goose_3d_point_clouds_side_by_side.jpg)


## 2025 Finalists

1. 🥇 Xiaoya Zhang from 株式会社EARTHBRAIN with a mIoU of 82.0% · \[[technical report](https://arxiv.org/abs/2506.06995)\]
# Class Definitions

IDs, colors and classes of our labeling policy can be obtained from [here](resources/labeling_policy.pdf). Below is a simplified excerpt of the table as well as a schematic view of the full ontology.

| Group        | Class                                                                                                                  |
|--------------|------------------------------------------------------------------------------------------------------------------------|
| Animal       | [animal](resources/labeling_policy.pdf#animal_label) |
| Construction | [bridge](resources/labeling_policy.pdf#bridge_label), [building](resources/labeling_policy.pdf#building_label), [container](resources/labeling_policy.pdf#container_label), [debris](resources/labeling_policy.pdf#debris_label), [fence](resources/labeling_policy.pdf#fence_label), [guard_rail](resources/labeling_policy.pdf#guard_rail_label), [tunnel](resources/labeling_policy.pdf#tunnel_label), [wall](resources/labeling_policy.pdf#wall_label), [wire](resources/labeling_policy.pdf#wire_label) |
| Human        | [person](resources/labeling_policy.pdf#person_label), [rider](resources/labeling_policy.pdf#rider_label) |
| Object       | [obstacle](resources/labeling_policy.pdf#obstacle_label), [pole](resources/labeling_policy.pdf#pole_label), [street_light](resources/labeling_policy.pdf#street_light_label), [rock](resources/labeling_policy.pdf#rock_label), [barrel](resources/labeling_policy.pdf#barrel_label), [pipe](resources/labeling_policy.pdf#pipe_label) |
| Road         | [bikeway](resources/labeling_policy.pdf#bikeway_label), [curb](resources/labeling_policy.pdf#curb_label), [pedestrian_crossing](resources/labeling_policy.pdf#pedestrian_crossing_label), [rail_track](resources/labeling_policy.pdf#rail_track_label), [road_marking](resources/labeling_policy.pdf#road_marking_label), [sidewalk](resources/labeling_policy.pdf#sidewalk_label) |
| Sign         | [barrier_tape](resources/labeling_policy.pdf#barrier_tape_label), [misc_sign](resources/labeling_policy.pdf#misc_sign_label), [traffic_cone](resources/labeling_policy.pdf#traffic_cone_label), [traffic_light](resources/labeling_policy.pdf#traffic_light_label), [traffic_sign](resources/labeling_policy.pdf#traffic_sign_label), [road_block](resources/labeling_policy.pdf#road_block_label), [boom_barrier](resources/labeling_policy.pdf#boom_barrier_label) |
| Sky          | [sky](resources/labeling_policy.pdf#sky_label) |
| Terrain      | [asphalt](resources/labeling_policy.pdf#asphalt_label), [cobble](resources/labeling_policy.pdf#cobble_label), [gravel](resources/labeling_policy.pdf#gravel_label), [soil](resources/labeling_policy.pdf#soil_label), [snow](resources/labeling_policy.pdf#snow_label) |
| Vegetation   | [bush](resources/labeling_policy.pdf#bush_label), [crops](resources/labeling_policy.pdf#crops_label), [forest](resources/labeling_policy.pdf#forest_label), [hedge](resources/labeling_policy.pdf#hedge_label), [high_grass](resources/labeling_policy.pdf#high_grass_label), [leaves](resources/labeling_policy.pdf#leaves_label), [low_grass](resources/labeling_policy.pdf#low_grass_label), [moss](resources/labeling_policy.pdf#moss_label), [scenery_vegetation](resources/labeling_policy.pdf#scenery_vegetation_label), [tree_crown](resources/labeling_policy.pdf#tree_crown_label), [tree_trunk](resources/labeling_policy.pdf#tree_trunk_label), [tree_root](resources/labeling_policy.pdf#tree_root_label) |
| Vehicle      | [bicycle](resources/labeling_policy.pdf#bicycle_label), [bus](resources/labeling_policy.pdf#bus_label), [car](resources/labeling_policy.pdf#car_label), [caravan](resources/labeling_policy.pdf#caravan_label), [heavy_machinery](resources/labeling_policy.pdf#heavy_machinery_label), [kick_scooter](resources/labeling_policy.pdf#kick_scooter_label), [motorcycle](resources/labeling_policy.pdf#motorcycle_label), [on_rails](resources/labeling_policy.pdf#on_rails_label), [trailer](resources/labeling_policy.pdf#trailer_label), [truck](resources/labeling_policy.pdf#truck) |
| Void         | [ego_vehicle](resources/labeling_policy.pdf#ego_vehicle_label), [outlier](resources/labeling_policy.pdf#outlier_label), [undefined](resources/labeling_policy.pdf#undefined_label) |
| Water        | [water](resources/labeling_policy.pdf#water_label) |


![Labeling Policy](resources/labels.png)

### Challenge Labels

Note that we use a different label map for our ICRA-challenges on [2D semantic segmentation](https://www.codabench.org/competitions/5743/) and [3D semantic segmentation](https://www.codabench.org/competitions/5743/). The label files can be downloaded from the competition websites or here:

- [2D challenge labels]({{ storage_url }}/challenge_labels_2d.zip)
- [3D challenge labels (v1.1.0)](https://zenodo.org/records/16942462)

The mapping from the original 64 class ontology to the challenge labels can be downloaded as well:

- [GOOSE_challenge_labelmapping](resources/challenge_label_mapping.csv)



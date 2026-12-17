# About

GOOSE is the **G**erman **O**utdoor and **O**ffroad Data**se**t and is a 2D & 3D semantic segmentation dataset framework with a modern dataset specification. The original specifcation came along with a main GOOSE dataset  containing 10000 frames. Another 5000 frames from additional platforms for finetuning and transfer learning is referred to as GOOSE-Ex dataset.

In contrast to existing datasets like [Cityscapes](https://www.cityscapes-dataset.com/) or [BDD100K](https://www.bdd100k.com/), the focus is on unstructured off-road environments, similar to [RELLIS-3D](https://github.com/unmannedlab/RELLIS-3D). 
GOOSE supports different [robot platforms](./platform-descriptions.md) and applications in the fields of mobile robotics and deep learning.

GOOSE contains annotated point clouds, segmentation masks from RGB and near-infrared (NIR) images, as well as accurate localization.

The initial release in 2024 contains annotated data from [MuCAR-3](./mucar3.md). The GOOSE-Ex dataset in the same framework with annotated data of [ALICE](./alice.md) and [Spot](./spot.md) will follow in Q1/2025.

## Data Privacy

We take your privacy seriously! All image raw data has been processed to blur faces and other personally identifiable information such as number plates. However, if you find yourself or personal belongings in this dataset and feel unwell about it, please [contact us](mailto:raphael.hagmanns@iosb.fraunhofer.de) and we will postprocess or remove the respective data. 

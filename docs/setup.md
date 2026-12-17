# Setup

The following guide shows how to download the dataset and weights into a prepaired environment in order to train or evaluate Deep-Learning models using the GOOSE Datasets. 

## Workspace Preparation

Create folder for the GOOSE Dataset:

```
mkdir goose-dataset && cd goose-dataset
```

??? info "Unzip"

    ```
    # Step 1: Unzip all three zip files
    unzip gooseEx_2d_test.zip -d gooseEx_2d_test
    unzip gooseEx_2d_train.zip -d gooseEx_2d_train
    unzip gooseEx_2d_val.zip -d gooseEx_2d_val

    # Step 2: Create the target directory structure
    mkdir -p goose-dataset/images/{test,train,val} goose-dataset/labels/{train,val}

    # Step 3: Move files from each unzipped folder to the final structure
    mv gooseEx_2d_test/{CHANGELOG,goose_label_mapping.csv,LICENSE} goose-dataset/
    mv gooseEx_2d_test/images/test/* goose-dataset/images/test/
    mv gooseEx_2d_train/images/train/* goose-dataset/images/train/
    mv gooseEx_2d_train/labels/train/* goose-dataset/labels/train/
    mv gooseEx_2d_val/images/val/* goose-dataset/images/val/
    mv gooseEx_2d_val/labels/val/* goose-dataset/labels/val/
    ```

Unzip files to match the following structure:

```
goose-dataset
├── CHANGELOG
├── goose_label_mapping.csv
├── LICENSE
├── images
│   ├── test
│   ├── train
│   └── val
└── labels
    ├── train
    └── val
```

## Download Dataset

Read our page on the [Dataset Structure](dataset-structure.md) to understand how the annotated datasets are organized.

!!! note "License"

    The GOOSE Datset is published under the [CC BY-SA 4.0 License](https://creativecommons.org/licenses/by-sa/4.0/).

You can directly download the preconfigured and zipped raw image, raw point cloud, and ground truth files below. We provide an alternative download link that should have highest availability but less download speed. Also, thanks to user casey, [GOOSE](https://academictorrents.com/details/2cb6b500ade20906534793937963664fa46e349d), [GOOSE-Ex](https://academictorrents.com/details/e58406cf3c21e608dc0d8c0be63387eab77040dc) and [GOOSE raw](https://academictorrents.com/details/fcbfe2be74bf9e2de1197c19046d5633a416925c) data is available as torrent on [https://academictorrents.com/](https://academictorrents.com/) as part of the [traversability analysis datasets](https://academictorrents.com/collection/traversability-analysis-datasets) collection.

### GOOSE

**GOOSE 2D Images**

- [training split]({{ storage_url }}/goose_2d_train.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/8v8aoO6B7dVzAJ4/download) (22.5 GB)
- [validation split]({{ storage_url }}/goose_2d_val.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/nXgZyiqVOUxrWI9/download) (2.9 GB)
- [test split]({{ storage_url }}/goose_2d_test.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/pgSQyZeHNT1vsU1/download) (3.4 GB, raw images only)

**GOOSE 3D Point Clouds**

- [training split]({{ storage_url }}/goose_3d_train.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/EZ6VFxH8tKSTt8J/download) (27 GB)
- [validation split]({{ storage_url }}/goose_3d_val.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/bpH7050VITEVnme/download) (3.3 GB)
- [test split]({{ storage_url }}/goose_3d_test.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/x1mXXdVZEfoaDrc/download) (3.3 GB, xyzi points only)

### GOOSE-Ex

**GOOSE-Ex 2D Images**

- [training split]({{ storage_url }}/gooseEx_2d_train.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/vaWHMNMDfayebuF/download) (15 GB)
- [validation split]({{ storage_url }}/gooseEx_2d_val.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/0FQUl4cEIggvBIe/download) (1.4 GB)
- [test split]({{ storage_url }}/gooseEx_2d_test.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/O4WYzMKyyS8CQfi/download) (2.3 GB)

**GOOSE-Ex 3D Point Clouds**

- [training split]({{ storage_url }}/gooseEx_3d_train.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/BwI165jXJIDarRu/download) (8.9 GB)
- [validation split]({{ storage_url }}/gooseEx_3d_val.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/SLqLWluKI5JhpaJ/download) (0.8 GB)
- [test split]({{ storage_url }}/gooseEx_3d_test.zip), [alternative](https://owncloud.fraunhofer.de/index.php/s/fqfVIHweObkD2ww/download) (1.6 GB)


## Download Pretrained Weights

We provide pretrained weights for some network architectures both for 2D and 3D semantic segmentation. For pretrained models that serve as baseline for our semantic segmentation challenge we refer to the competition pages for [2D semantic segmentation](https://www.codabench.org/competitions/5743/) and [3D semantic segmentation](https://www.codabench.org/competitions/5743/).

Create `models` folder inside the dataset root and download your preferred model. 

### 2D Image Segmentation

We mainly evaluate our dataset on ppliteseg and ddrnet networks, which both have a good tradeoff between realtime capabilities and quality.

- [PP-LiteSeg](https://arxiv.org/pdf/2204.02681v1.pdf) [[2](#References)] uses an encoder-decoder
structure with a lightweight attention-based fusion model.
- [DDRNet](https://arxiv.org/pdf/2101.06085.pdf) [[3](#References)] uses a typical two-stream architecture which fuses both branches at different depths within the network. 

| Model      | Model Name [Download]                                        | Dataset  | Resolution | # Classes | mIoU / % |
|------------|--------------------------------------------------------------|----------|------------|-----------|----------|
| PP-LiteSeg | [ppliteseg_category_512]({{ storage_url }}/models/ppliteseg_category_512.pth) | GOOSE-2D | 512x512    | 12        | 67.21    |
| PP-LiteSeg | [ppliteseg_class_512]({{ storage_url }}/models/ppliteseg_class_512.pth)       | GOOSE-2D | 512x512    | 64        | 45.09    |
| DDRNet     | [ddrnet_category_512]({{ storage_url }}/models/ddrnet_category_512.pth)       | GOOSE-2D | 512x512    | 12        | 70.23    |
| DDRNet     | [ddrnet_class_512]({{ storage_url }}/models/ddrnet_class_512.pth)             | GOOSE-2D | 512x512    | 64        | 46.53    |

### 3D Pointcloud Segmentation

We evaluate our dataset on the [ptv3](https://github.com/Pointcept/PointTransformerV3) model. Weights and example code will be published soon.

# References

2. <a name="ppliteseg"></a> Peng et al. "PP-LiteSeg: A Superior Real-Time Semantic Segmentation Model" [https://arxiv.org/abs/2204.02681](https://arxiv.org/abs/2204.02681) (2022)
3. <a name="ddrnet"></a> Pan et al. "Deep Dual-Resolution Networks
for Real-Time and Accurate Semantic Segmentation of Traffic Scenes" in IEEE Trans. Intell. Transp. Syst. (2022)

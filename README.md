# seg_and_quant_pipeline
#### Pipeline begins with cutting cores followed by segmentation and quantification
## Cutting Cores
#### To utilize cutting cores script, ensure you have pipeline_functions.py, Pipeline_Management.csv, and screen images.
### Description:
#### The script facilitates user to input raw images and choose a storage directory for your experiment.
#### Before segmentation your experiment needs to cut just the region with cells. If your experiment has separate wells or tissue/cores, then each core/well should be highlighted.
#### The script offers flexibility by allowing users to choose between rectangular and polygonal core cutting methods. Depending on your experiment you can select rectangular cores or polygons, but the default prompts you to cut rectangular cores.
## View and produce segmentation
#### To run this script, ensure you have Segmentation_Info.csv and Screen images.
#### The segmentation process initiates by selecting the experiment folder where you have raw images.
#### Users can opt for bulk segmentation or single core segmentation.
#### For bulk segmentation, choose the preferred method and model. Alternatively, opt for single core segmentation to segment individual cores.
### Description:
#### The script utilizes deep learning-based segmentation methods, such as Cellpose and Deepcell. These methods offer various built-in models for nuclei, cytoplasm, and more. Refer to the documentation links below for further insights.
#### Cellpose:  https://cellpose.readthedocs.io/en/latest/
#### Deepcell: https://deepcell.readthedocs.io/en/latest/
## Quantification
#### Input the experiment directory followed by the segmented masks for quantification.
### Description:
#### Quantification is facilitated by the regionprops function, which measures properties like area, centroid, bounding box, and intensity statistics (mean, median, standard deviation) for each segmented object. The results are stored in a CSV file for further analysis.

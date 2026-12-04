import os

# CUB Constants
# CUB data is downloaded from the CBM release.
# Dataset: https://worksheets.codalab.org/rest/bundles/0xd013a7ba2e88481bbc07e787f73109f5/ 
# Metadata and splits: https://worksheets.codalab.org/bundles/0x5b9d528d2101418b87212db92fea6683
CUB_DATA_DIR = "/path/to/cub_dataset"
CUB_PROCESSED_DIR = "/path/to/class_attr_data_10"


# Root folder of the datasets (set the environment variable PCBM_DATA_DIR to change it).
# Each location below can also be overridden with its own environment variable.
DATA_ROOT = os.environ.get("PCBM_DATA_DIR", "./data")

# Derm data constants
# Derm7pt is obtained from : https://derm.cs.sfu.ca/Welcome.html
DERM7_FOLDER = os.environ.get("DERM7_FOLDER", os.path.join(DATA_ROOT, "DERM7_dataset", "release_v0"))
DERM7_META = os.path.join(DERM7_FOLDER, "meta", "meta.csv")
DERM7_TRAIN_IDX = os.path.join(DERM7_FOLDER, "meta", "train_indexes.csv")
DERM7_VAL_IDX = os.path.join(DERM7_FOLDER, "meta", "valid_indexes.csv")

# Ham10000 can be obtained from : https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000
HAM10K_DATA_DIR = os.environ.get("HAM10K_DATA_DIR", os.path.join(DATA_ROOT, "HAM_dataset"))


# BRODEN concept bank
BRODEN_CONCEPTS = os.environ.get("BRODEN_CONCEPTS", os.path.join(DATA_ROOT, "broden_concepts"))

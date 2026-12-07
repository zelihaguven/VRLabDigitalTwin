#!/bin/bash
# Recon v2: ALIKED + LightGlue SfM over photos (no panoramas) + video frames
set -x
export PATH="/c/Users/tahaz/AppData/Local/Programs/Python/Python312/Lib/site-packages/torch/lib:$PATH"
C="/c/Users/tahaz/AppData/Local/Programs/COLMAP/bin/colmap.exe"
R="/c/Users/tahaz/Documents/MACHINE LEARNING/COMPUTER VISION/VR/Dataset/Recon_v2"
cd "$R"
DB=database.db
rm -f $DB
"$C" feature_extractor --database_path $DB --image_path images \
  --ImageReader.single_camera_per_folder 1 --ImageReader.camera_model RADIAL \
  --FeatureExtraction.type ALIKED_N16ROT --FeatureExtraction.max_image_size 1600 \
  --AlikedExtraction.max_num_features 4096 --log_target stderr || exit 1
"$C" exhaustive_matcher --database_path $DB \
  --FeatureMatching.type ALIKED_LIGHTGLUE --FeatureMatching.guided_matching 1 --log_target stderr || exit 1
mkdir -p sparse_inc sparse_glob
"$C" mapper --database_path $DB --image_path images --output_path sparse_inc \
  --Mapper.min_num_matches 10 --Mapper.init_min_num_inliers 50 --Mapper.abs_pose_min_num_inliers 15 \
  --Mapper.abs_pose_min_inlier_ratio 0.15 --Mapper.ba_refine_principal_point 0 --log_target stderr
"$C" global_mapper --database_path $DB --image_path images --output_path sparse_glob --log_target stderr
for m in sparse_inc/* sparse_glob/*; do echo "== $m"; "$C" model_analyzer --path "$m" 2>&1 | grep -E "Registered|Points|Mean reprojection|Cameras"; done
echo SFM_DONE

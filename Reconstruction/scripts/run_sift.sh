#!/bin/bash
set -x
C="/c/Users/tahaz/AppData/Local/Programs/COLMAP/bin/colmap.exe"
cd "/c/Users/tahaz/Documents/MACHINE LEARNING/COMPUTER VISION/VR/Dataset/Recon_v2"
DB=db_sift.db; rm -f $DB; rm -rf sp_sift; mkdir -p sp_sift
"$C" feature_extractor --database_path $DB --image_path images \
  --ImageReader.single_camera_per_folder 1 --ImageReader.camera_model RADIAL \
  --FeatureExtraction.type SIFT --FeatureExtraction.max_image_size 2000 \
  --SiftExtraction.max_num_features 12000 --SiftExtraction.estimate_affine_shape 1 --SiftExtraction.domain_size_pooling 1 --log_target stderr || exit 1
"$C" exhaustive_matcher --database_path $DB --FeatureMatching.guided_matching 1 \
  --SiftMatching.max_ratio 0.85 --log_target stderr || exit 1
"$C" mapper --database_path $DB --image_path images --output_path sp_sift \
  --Mapper.min_num_matches 12 --Mapper.init_min_num_inliers 40 --Mapper.abs_pose_min_num_inliers 12 \
  --Mapper.abs_pose_min_inlier_ratio 0.1 --Mapper.ba_refine_principal_point 0 --Mapper.multiple_models 1 --log_target stderr
for m in sp_sift/*; do echo "== $m"; "$C" model_analyzer --path "$m" 2>&1 | grep -E "Registered|Points|reprojection"; done
echo SIFT_DONE

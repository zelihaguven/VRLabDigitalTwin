#!/bin/bash
source "/mnt/c/Users/tahaz/Documents/MACHINE LEARNING/COMPUTER VISION/VR/Dataset/Recon_v2/env_cuda.sh"
SRC="/mnt/c/Users/tahaz/Documents/MACHINE LEARNING/COMPUTER VISION/VR/Dataset/Recon_v2/undist1200"
rm -rf $HOME/lab_v2_data; mkdir -p $HOME/lab_v2_data
cp -r "$SRC/images" "$SRC/sparse" $HOME/lab_v2_data/
cd $HOME/nerfstudio
ns-train splatfacto --data $HOME/lab_v2_data --output-dir $HOME/ns_lab_v4 \
  --max-num-iterations ${ITERS:-15000} --vis tensorboard \
  --pipeline.datamanager.cache-images gpu \
  --pipeline.model.use-scale-regularization True \
  --pipeline.model.cull-alpha-thresh 0.02 \
  --pipeline.model.densify-grad-thresh 0.0012 \
  --pipeline.model.stop-split-at 7000 \
  colmap --colmap-path sparse/0 --images-path images --downscale-factor 1
echo TRAIN_EXIT $?

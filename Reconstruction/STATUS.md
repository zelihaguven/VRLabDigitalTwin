# Lab 3DGS reconstruction – status

**Short version:** the COLMAP part is done and is much better than before. The Gaussian Splatting
training is the blocker: on a 6 GB laptop GPU (RTX 3060) it runs out of GPU memory partway through.

## What is done
- **COLMAP (SIFT, GPU):** 115 of 119 images (73 photos + 46 video frames) registered in ONE connected
  model (19,929 points, 1.10 px mean reprojection error). The previous model had only 23 images.
- Panoramas excluded; photos converted upright; one camera per lens/orientation group.
- Model is in `Reconstruction/colmap_sparse_model/` (COLMAP binary format, 26 MB).
- Scripts to reproduce: `Reconstruction/scripts/` (`run_sift.sh` = COLMAP, `train_v2.sh` = Splatfacto).
- Images are NOT in the repo (too big). The source photos are in the shared `Kimya laboratuvarı` folder.

## What is not done
- **Gaussian Splatting training did not complete.** Tried 5 times with nerfstudio Splatfacto:
  the first runs reached ~11–12k iterations and then slowed from ~10 ms to ~2.5 s per iteration
  because the Gaussian count filled the 6 GB of GPU memory (spilling to system RAM).
  A third run with stricter Gaussian limits was still running when this was written.
- So the splat in `Assets/StreamingAssets/` is still the OLD one (23 images, 3k iterations) and still looks bad.

## Fastest way to finish
Someone with a GPU of 12 GB or more can train from the model above:
1. Undistort: `colmap image_undistorter --image_path <images> --input_path Reconstruction/colmap_sparse_model --output_path undist --output_type COLMAP --max_image_size 1600`
2. Put the result's `sparse/*.bin` into `undist/sparse/0/`, then run
   `ns-train splatfacto --data undist colmap --colmap-path sparse/0 --images-path images --downscale-factor 1`
3. `ns-export gaussian-splat`, copy the PLY to `Assets/StreamingAssets/`, and set `m_SourcePath` on the `Lab_3DGS` object.
(Any 3DGS trainer that reads COLMAP output works, e.g. original 3DGS, Postshot, or a cloud GPU.)

## Notes
- Splatfacto on this machine needs `CUDA_HOME` pointed at the nerfstudio pixi env (see `scripts/env_cuda.sh`).
- 7.7 s video was extracted at 6 fps and helped connect the photos.

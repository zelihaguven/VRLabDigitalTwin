export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libstdc++.so.6
E=$HOME/nerfstudio/.pixi/envs/default
export CUDA_HOME=$E
export PATH=$E/bin:$PATH
export CC=$E/bin/x86_64-conda-linux-gnu-gcc CXX=$E/bin/x86_64-conda-linux-gnu-g++
export TORCH_CUDA_ARCH_LIST="8.6" MAX_JOBS=2

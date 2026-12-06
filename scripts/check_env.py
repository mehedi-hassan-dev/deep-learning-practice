"""Environment thik ase ki na ta check korer script"""

import sys

import torch
import torchvision

from dlp.utils import get_device, set_seed

set_seed(42)
print("Python     :", sys.version.split()[0])
print("torch      :", torch.__version__)
print("torchvision:", torchvision.__version__)
print("Device     :", get_device())
print("Random test:", torch.rand(2, 2))
print("Environment ok")

"""seed ও device সংক্রান্ত ছোট সাহায্যকারী ফাংশন।"""

import random

import numpy as np
import torch


def set_seed(seed: int = 42) -> None:
    """ফলাফল প্রতিবার একই পেতে সব random seed ঠিক করে।"""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def get_device() -> torch.device:
    """GPU থাকলে GPU, না থাকলে CPU ফেরত দেয়।"""
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")

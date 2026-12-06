import torch

from dlp.utils import get_device, set_seed


def test_set_seed_is_reproducible():
    set_seed(1)
    a = torch.rand(3)
    set_seed(1)
    b = torch.rand(3)
    assert torch.equal(a, b)


def test_get_device_returns_valid_device():
    assert get_device().type in {"cpu", "cuda"}

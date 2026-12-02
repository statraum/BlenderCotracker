import torch
import torch.nn.functional as F

def main(video, interp_shape):
    B, T, C, H, W = video.shape

    video = video.reshape(B * T, C, H, W)
    video = F.interpolate(
        video, tuple(interp_shape[::-1]), mode="bilinear", align_corners=True
    )
    video = video.reshape(B, T, 3, interp_shape[1], interp_shape[0])

    scale = ((interp_shape[1]-1) / (H-1),(interp_shape[0]-1) / (W-1))

    return video, scale
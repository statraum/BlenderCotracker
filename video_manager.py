import bpy
import numpy as np
import itertools
import imageio.v3 as imageio
import torch

V_HEIGHT = 0
V_WIDTH = 0

def get_frames(context, clip):
    V_OFFSET = 0
    V_START = 0
    V_END = 0
    global V_HEIGHT
    global V_WIDTH

    scene = context.scene

    V_OFFSET = scene.frame_start-clip.frame_start
    V_WIDTH, V_HEIGHT = clip.size

    V_START = max(0, V_OFFSET)
    V_END = min(clip.frame_duration, scene.frame_end-clip.frame_start)

    frames = np.stack(list(itertools.islice(imageio.imiter(bpy.path.abspath(clip.filepath)), V_START, V_END+1)))
    #frames = imageio.imread(clip)
    frames = torch.from_numpy(frames).permute(0,3,1,2)[None].to(torch.float16)

    return(frames)


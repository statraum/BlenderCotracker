import bpy
import torch
import numpy as np
import os
from . import tracker_manager, video_manager, model_manger, interpolate, predictor
import imageio.v3 as imageio
import time


def execute(self, context):

        time1=time.time()

        clip = context.space_data.clip
        if clip is None:
                self.report({'ERROR'}, "No clip loaded")
                return {'CANCELLED'}

        #Asks torch to do inference

        self.report({'INFO'}, f"Start {time.time()-time1}")
        time1=time.time()

        interp_shape = (512, 288)

        DEVICE = model_manger.DEVICE

        self.report({'INFO'}, f"modelmanagerget {time.time()-time1}")
        time1=time.time()

        #frame = video_manager.get_frames(context, clip)

        video = video_manager.get_frames(context, clip)

        self.report({'INFO'}, f"Get frames {time.time()-time1}")
        time1=time.time()
        
        video, scale = interpolate.main(video, interp_shape)

        np.random.randint(0, 256, (100,100,3))

        for x,frame in enumerate(video[0]):
                imageio.imwrite(f"C:/Users/Admin/Desktop/Bad time/ART/CoTrackingVideo/debug/{x}.png", frame.permute(1,2,0).detach().cpu().to(torch.uint8).numpy())

        self.report({'INFO'}, f"Interpolate {time.time()-time1}")
        time1=time.time()

        video = video.to(DEVICE)

        self.report({'INFO'}, f"Video To device {time.time()-time1}")
        time1=time.time()

        selected_tracks = tracker_manager.get_trackers(context, clip)

        self.report({'INFO'}, f"get_trackers {time.time()-time1}")
        time1=time.time()

        track_queries = torch.tensor(selected_tracks, dtype=torch.float32)[None].to(DEVICE)

        self.report({'INFO'}, f"track tensorifize {time.time()-time1}")
        time1=time.time()

        with torch.no_grad():
                tracks, visibility = model_manger.cotracker_model(video, queries=track_queries, backward_tracking=True, scale=scale)
        tracks, visibility = tracks.cpu(), visibility.cpu()

        self.report({'INFO'}, f"inference {time.time()-time1}")
        time1=time.time()

        self.report({'INFO'}, f"tracks.shape:{tracks.shape} and vis.shape:{visibility.shape}")

        tracker_manager.add_trackers(context, clip, tracks, visibility)

        return {'FINISHED'}

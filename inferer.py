import bpy
import torch
import numpy as np
import os
from . import tracker_manager, video_manager, model_manger, interpolate



def execute(self, context):

        clip = context.space_data.clip
        if clip is None:
                self.report({'ERROR'}, "No clip loaded")
                return {'CANCELLED'}

        #Asks torch to do inference

        DEVICE = model_manger.DEVICE

        frame = context.scene.frame_current

        video = interpolate.main(video_manager.get_frames(context, clip)).to(DEVICE)
        selected_tracks = tracker_manager.get_trackers(context, clip)
        track_queries = torch.tensor(selected_tracks, dtype=torch.float32)[None].to(DEVICE)

        with torch.no_grad():
                tracks, visibility = model_manger.cotracker_model(video, queries=track_queries, backward_tracking=True)
        tracks, visibility = tracks.cpu(), visibility.cpu()
        self.report({'INFO'}, f"tracks.shape:{tracks.shape} and vis.shape:{visibility.shape}")
        tracker_manager.add_trackers(context, clip, tracks, visibility)

        return {'FINISHED'}

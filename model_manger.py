import bpy
import torch
import numpy as np
import os

HasModel = False
cotracker_model = False

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"



def execute(self, context):

        global HasModel
        global cotracker_model

        print(f"Downloading Cotracker3")     #console report

        self.report({'INFO'}, f"Downloading Cotracker....")   #blender report

        model_dir = bpy.utils.extension_path_user(__package__, create=True)
        os.environ["TORCH_HOME"] = model_dir

        cotracker_model = torch.hub.load("facebookresearch/co-tracker", "cotracker3_offline").to(DEVICE)
        HasModel = True

        return {'FINISHED'}
    

def checkmodel():

    global HasModel
    global cotracker_model


    if (os.path.isdir(f"{bpy.utils.extension_path_user(__package__)}/hub")):

        print("WE GOT MODELS!!")
        HasModel=True
        cotracker_model = torch.hub.load("facebookresearch/co-tracker", "cotracker3_offline").to(DEVICE)

    else:
        print("I done aint got models")

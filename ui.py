import bpy
from . import dependency_manager

init = False

def option_2_enabled(context):
    return False


class COTRACKER_MT_options(bpy.types.Menu):
    bl_label = "Options"

    def draw(self, context):
        self.layout.prop_enum(context.scene, "cotracker_option", 'OPTION_1')
        row = self.layout.row()
        row.enabled = option_2_enabled(context)
        row.prop_enum(context.scene, "cotracker_option", 'OPTION_2')

class COTRACKER_PT_main_panel(bpy.types.Panel):
    bl_label = "Tracker"
    bl_idname = "COTRACKER_PT_main_panel"
    bl_space_type = 'CLIP_EDITOR'
    bl_region_type = 'UI'
    bl_category = "Co-Tracker3"

    def draw(self, context):
        layout = self.layout
        if (dependency_manager.WEHAVEDEPS):
            from . import model_manger
            if (init):      
                if (model_manger.HasModel):
                    layout.operator("cotracker.infer")      #Look at these if statements dawg I'm just like yandere dev
                    layout.label(text="!!! have at least a single track with a marker at the current frame selected")
                    layout.operator("cotracker.cuda_get")
                else:
                    layout.operator("cotracker.download_model")
            else:
                layout.operator("cotracker.initialize")
        else:
            layout.operator("cotracker.download_deps")
            layout.label(text="Restart Blender after download pls thx")

        layout.separator()
        label = "Option 1" if context.scene.cotracker_option == 'OPTION_1' else "Option 2"
        layout.separator()
        layout.operator("cotracker.cuda_get")
        layout.menu("COTRACKER_MT_options", text=label)

class COTRACKER_OT_infer(bpy.types.Operator):

    bl_idname = "cotracker.infer"      #one dot nd lowercase
    bl_label = "Run inference"    
    bl_description = "runs inference AI b2b SaSS"
    bl_options = {'REGISTER'} 

    def execute(self, context):
        from . import inferer
        return inferer.execute(self, context)



class COTRACKER_OT_cuda(bpy.types.Operator):

    bl_idname = "cotracker.cuda_get"      #one dot nd lowercase
    bl_label = "get cuda"    
    bl_description = "hello"
    bl_options = {'REGISTER'} 

    def execute(self, context):
        dependency_manager.install_cuda()
        return {'FINISHED'}
    
class COTRACKER_OT_download_model(bpy.types.Operator):
    
    bl_idname = "cotracker.download_model"      #one dot nd lowercase
    bl_label = "Download CoTracker3"    
    bl_description = "Downloads CoTracker3 from hugging face"
    bl_options = {'REGISTER'}

    def execute(self, context):
        from . import model_manger
        return model_manger.execute(self, context)

class COTRACKER_OT_initialize(bpy.types.Operator):
    
    bl_idname = "cotracker.initialize"      #one dot nd lowercase
    bl_label = "Initialize the plugin"    
    bl_description = "Loading a model can take a while and I don't want it to take up your time when you open blender <3"
    bl_options = {'REGISTER'}

    def execute(self, context):
        global init
        from . import model_manger
        model_manger.checkmodel()
        init = True
        return {'FINISHED'}

class COTRACKER_OT_download_deps(bpy.types.Operator):

    #Implementing addon downloading caused me to do a lot of
    #Code rearanged which looks quite ugle

    # WIllFix™

    bl_idname = "cotracker.download_deps"      #one dot nd lowercase
    bl_label = "Install dependencies"    
    bl_description = "Downloads torch and whatever else"
    bl_options = {'REGISTER'}

    def execute(self, context):
        return dependency_manager.install_deps()

# Born to die forced to register

def register():
    bpy.types.Scene.cotracker_option = bpy.props.EnumProperty(
        name="Option",
        items=(
            ('OPTION_1', "Option 1", " option 1"),
            ('OPTION_2', "Option 2", " option 2"),
        ),
        default='OPTION_1',
    )
    bpy.utils.register_class(COTRACKER_MT_options)
    bpy.utils.register_class(COTRACKER_PT_main_panel)
    bpy.utils.register_class(COTRACKER_OT_infer)
    bpy.utils.register_class(COTRACKER_OT_download_model)
    bpy.utils.register_class(COTRACKER_OT_download_deps)
    bpy.utils.register_class(COTRACKER_OT_initialize)
    bpy.utils.register_class(COTRACKER_OT_cuda)
def unregister():
    bpy.utils.unregister_class(COTRACKER_OT_cuda)
    bpy.utils.unregister_class(COTRACKER_OT_initialize)
    bpy.utils.unregister_class(COTRACKER_OT_download_deps)
    bpy.utils.unregister_class(COTRACKER_OT_download_model)
    bpy.utils.unregister_class(COTRACKER_OT_infer)
    bpy.utils.unregister_class(COTRACKER_PT_main_panel)
    bpy.utils.unregister_class(COTRACKER_MT_options)
    del bpy.types.Scene.cotracker_option

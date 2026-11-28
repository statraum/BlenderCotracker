import bpy 
import importlib.util, subprocess, sys

DEPS = {"torch":"torch", "numpy":"numpy", "PIL":"pillow", "imageio":"imageio[ffmpeg]"}

WEHAVEDEPS = False

def check_deps():
    global WEHAVEDEPS
    WEHAVEDEPS = True
    for dep in DEPS:
        if (not importlib.util.find_spec(dep)):
            WEHAVEDEPS = False


def install_deps():
    #dependencies at an unreasonable size!

    missing = [pip for mod, pip in DEPS.items() if importlib.util.find_spec(mod) is None]

    dep_dir = bpy.utils.user_resource('SCRIPTS', path="modules", create=True)

    flags = {"creationflags": subprocess.CREATE_NO_WINDOW} if sys.platform == "win32" else {}

    result = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "--target", dep_dir, *missing],
                   capture_output=True, text=True, **flags)

    if result.returncode != 0:
        print(result.stderr[-2000:])
        return{'CANCELLED'}
    importlib.invalidate_caches()
    from . import model_manger
    model_manger.checkmodel()
    check_deps()
    return {'FINISHED'}

def install_cuda():

    dep_dir = bpy.utils.user_resource('SCRIPTS', path="modules", create=True)


    flags = {"creationflags": subprocess.CREATE_NO_WINDOW} if sys.platform == "win32" else {}

    result = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "--target", dep_dir, "torch", "--index-url", "https://download.pytorch.org/whl/cu128"],
                       capture_output=True, text=True, **flags)

    if result.returncode != 0:
        print(result.stderr[-2000:])
        return{'CANCELLED'}
    importlib.invalidate_caches()
    from . import model_manger
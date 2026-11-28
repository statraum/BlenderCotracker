from . import ui, dependency_manager

modules = (ui,)
def register():
    for m in modules:
        m.register()
    dependency_manager.check_deps()


def unregister():
    for m in reversed(modules):
        m.unregister()
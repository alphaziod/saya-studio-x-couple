"""ComfyUI-Manager entry point.

The actual node pack lives in ``files/custom_nodes/Saya_Couple``. When this
repository is cloned straight into ``ComfyUI/custom_nodes`` (what
ComfyUI-Manager's git-clone install does), this shim loads that sub-package and
re-exports what ComfyUI looks for.
"""

import importlib.util
import os
import sys

_PACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files", "custom_nodes", "Saya_Couple")
_PACK_NAME = "saya_couple_pack"


def _load_pack():
    module = sys.modules.get(_PACK_NAME)
    if module is not None:
        return module
    spec = importlib.util.spec_from_file_location(
        _PACK_NAME,
        os.path.join(_PACK_DIR, "__init__.py"),
        submodule_search_locations=[_PACK_DIR],
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[_PACK_NAME] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(_PACK_NAME, None)
        raise
    return module


_pack = _load_pack()

NODE_CLASS_MAPPINGS = _pack.NODE_CLASS_MAPPINGS
NODE_DISPLAY_NAME_MAPPINGS = _pack.NODE_DISPLAY_NAME_MAPPINGS
# ComfyUI resolves WEB_DIRECTORY relative to this folder.
WEB_DIRECTORY = "./files/custom_nodes/Saya_Couple/web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]

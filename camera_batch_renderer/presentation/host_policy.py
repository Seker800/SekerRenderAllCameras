"""Generated host policy for blender-5.2-lts; do not edit the staged copy."""

from __future__ import annotations

from .host_drivers import AsyncTimerDriver

TARGET_ID = 'blender-5.2-lts'
TARGET_LABEL = '5.2 LTS'
SUPPORTED_VERSION_MIN = (5, 2, 0)
SUPPORTED_VERSION_MAX = (5, 3, 0)
HOST_DRIVER_CLASS = AsyncTimerDriver
OPERATOR_START_RESULT = {'FINISHED'}


def ensure_supported_version() -> None:
    import bpy  # noqa: PLC0415

    version = tuple(bpy.app.version[:3])
    if version < SUPPORTED_VERSION_MIN or version >= SUPPORTED_VERSION_MAX:
        raise RuntimeError(
            f"Package {TARGET_ID} supports Blender {SUPPORTED_VERSION_MIN} to "
            f"{SUPPORTED_VERSION_MAX}, but Blender {version} is running"
        )

"""Blender Extension entry point."""

from __future__ import annotations

bl_info = {
    "name": "Render All Cameras",
    "author": "Seker800",
    "version": (0, 10, 3),
    "blender": (5, 2, 0),
    "location": "3D Viewport > Sidebar > Batch Render; Properties > Output",
    "description": "Render still images from every camera in the current scene",
    "category": "Render",
}


def register() -> None:
    from .presentation import register as register_presentation
    from .presentation.host_policy import ensure_supported_version

    ensure_supported_version()
    register_presentation()


def unregister() -> None:
    from .presentation import unregister as unregister_presentation

    unregister_presentation()

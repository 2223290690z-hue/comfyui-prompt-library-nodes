from aiohttp import web
from server import PromptServer

from .nodes import (
    NODE_CLASS_MAPPINGS,
    NODE_DISPLAY_NAME_MAPPINGS,
    WEB_DIRECTORY,
    preview_payload,
)
from .prompt_aspect_latent_router import (
    NODE_CLASS_MAPPINGS as ROUTER_CLASS_MAPPINGS,
    NODE_DISPLAY_NAME_MAPPINGS as ROUTER_DISPLAY_NAME_MAPPINGS,
)

NODE_CLASS_MAPPINGS.update(ROUTER_CLASS_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(ROUTER_DISPLAY_NAME_MAPPINGS)


@PromptServer.instance.routes.post("/prompt_manager/preview")
async def prompt_manager_preview(request):
    data = await request.json()
    return web.json_response(preview_payload(data))


__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]

"""Source extractors for sister personality data."""

from .youtube import YouTubeSource
from .tiktok import TikTokSource
from .xiaohongshu import XiaohongshuSource
from .instagram import InstagramSource
from .twitter import TwitterSource
from .discord import DiscordSource
from .wechat import WeChatSource
from .groupchat import GroupChatSource
from .manual import ManualSource

SOURCE_REGISTRY = {
    "youtube": YouTubeSource,
    "tiktok": TikTokSource,
    "xiaohongshu": XiaohongshuSource,
    "xhs": XiaohongshuSource,
    "instagram": InstagramSource,
    "twitter": TwitterSource,
    "discord": DiscordSource,
    "wechat": WeChatSource,
    "groupchat": GroupChatSource,
    "manual": ManualSource,
}

__all__ = [
    "YouTubeSource",
    "TikTokSource",
    "XiaohongshuSource",
    "InstagramSource",
    "TwitterSource",
    "DiscordSource",
    "WeChatSource",
    "GroupChatSource",
    "ManualSource",
    "SOURCE_REGISTRY",
]

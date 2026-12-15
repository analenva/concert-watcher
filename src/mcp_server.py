import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mcp.server.mcpserver import MCPServer

from src.api.ticketmaster import get_events, find_attraction
from src.config.favorites import load_favorites, save_favorites
from src.pipeline.search import _normalise_name, find_favorite_concerts

mcp = MCPServer("concert-watcher")


@mcp.tool()
def list_favorite_bands() -> list[str]:
    """List the bands configured as favorites."""
    return load_favorites()


@mcp.tool()
def find_favorite_concerts_in_sweden() -> list[dict]:
    """Find upcoming music events in Sweden featuring any favorite band."""
    return find_favorite_concerts(get_events())


@mcp.tool()
def add_favorite_band(artist: str) -> str:
    """Add an artist to the favorite bands list.

    Use the artist's name as it is spelled on Ticketmaster so concerts can be matched.
    """
    artist = " ".join(artist.split())
    if not artist:
        return "Artist name cannot be empty."

    bands = load_favorites()
    if any(_normalise_name(band) == _normalise_name(artist) for band in bands):
        return f"{artist} is already in the favorites list."

    bands.append(artist)
    save_favorites(bands)

    message = f"Added {artist} to the favorites list."
    if not find_attraction(artist):
        message += " Warning: Ticketmaster has no artist with exactly this name, so no concerts may be found."
    return message


if __name__ == "__main__":
    mcp.run()  # stdio transport by default

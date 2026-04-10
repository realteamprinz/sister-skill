"""CLI entry point for sister-skill.

Usage:
    python distill.py distill <name> <source> <input>
    python distill.py talk <name> <message>
    python distill.py groupchat <names...> --scenario "..."
    python distill.py list
    python distill.py show <name>
"""

from __future__ import annotations

import json
import sys
from typing import Optional, Tuple

try:
    import click
except ImportError:
    print("Error: click is required. Install with: pip install click")
    sys.exit(1)

from src.distiller import SisterDistiller
from src.interaction.voice import SisterVoice
from src.interaction.groupchat_sim import GroupChatSimulator
from src.utils.storage import SisterStorage


@click.group()
@click.option(
    "--storage", "-s",
    default=None,
    help="Custom storage directory (default: ~/.sister-skill/)",
)
@click.pass_context
def cli(ctx: click.Context, storage: str | None) -> None:
    """sister-skill: Distill your sisters.

    A self-learning AI skill that captures the personality, voice,
    and energy of the sisters in your life.
    """
    ctx.ensure_object(dict)
    ctx.obj["storage_path"] = storage


@cli.command()
@click.argument("name")
@click.argument("source_type")
@click.argument("input_data")
@click.option(
    "--relationship", "-r",
    default="friend",
    help="Your relationship to this person (for manual source).",
)
@click.option(
    "--include-comments", is_flag=True,
    help="Include comment/reply analysis (YouTube, XHS).",
)
@click.option(
    "--target-user", "-u",
    default=None,
    help="Target username in multi-user exports (Discord, WeChat, GroupChat).",
)
@click.pass_context
def distill(
    ctx: click.Context,
    name: str,
    source_type: str,
    input_data: str,
    relationship: str,
    include_comments: bool,
    target_user: str | None,
) -> None:
    """Distill personality from a source.

    NAME is the sister's name.
    SOURCE_TYPE is one of: youtube, tiktok, xiaohongshu, instagram,
    twitter, discord, wechat, groupchat, manual.
    INPUT_DATA is the source-specific input (URL, file path, or text).
    """
    storage_path = ctx.obj.get("storage_path")
    distiller = SisterDistiller(name, storage_path=storage_path)

    kwargs = {}
    if relationship:
        kwargs["relationship"] = relationship
    if include_comments:
        kwargs["include_comments"] = True
    if target_user:
        kwargs["target_user"] = target_user

    try:
        profile = distiller.distill(source_type, input_data, **kwargs)
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)

    archetype = profile.get("archetype", {})
    points = profile.get("meta", {}).get("data_point_count", 0)
    sources = profile.get("meta", {}).get("sources_used", [])

    click.echo(f"\nDistilled: {name}")
    click.echo(f"  Archetype: {archetype.get('name', '?')} {archetype.get('emoji', '')}")
    click.echo(f"  Data points: {points}")
    click.echo(f"  Sources used: {', '.join(sources)}")

    confidence = distiller.get_confidence_summary()
    click.echo("\n  Confidence:")
    for dim, conf in sorted(confidence.items()):
        bar = _confidence_bar(conf)
        click.echo(f"    {dim}: {bar} {conf:.0%}")

    click.echo(f"\n  Profile saved to storage.")


@cli.command()
@click.argument("name")
@click.argument("message")
@click.option(
    "--context", "-c",
    default=None,
    help="Context: dm, group_chat, instagram_comment, crisis_support.",
)
@click.pass_context
def talk(ctx: click.Context, name: str, message: str, context: str | None) -> None:
    """Talk to a distilled sister.

    NAME is the sister's name.
    MESSAGE is what you want to say to her.
    """
    storage_path = ctx.obj.get("storage_path")
    storage = SisterStorage(storage_path)
    profile = storage.load_profile(name)

    if profile is None:
        click.echo(f"Error: No profile found for '{name}'. Run distill first.", err=True)
        sys.exit(1)

    voice = SisterVoice()
    response = voice.respond(profile, message, context=context)

    archetype = profile.get("archetype", {})
    click.echo(f"\n{name} {archetype.get('emoji', '')}: {response}\n")


@cli.command()
@click.argument("names", nargs=-1, required=True)
@click.option(
    "--scenario", "-s",
    required=True,
    help="The conversation scenario.",
)
@click.option(
    "--max-messages", "-n",
    default=20,
    help="Maximum messages to generate.",
)
@click.pass_context
def groupchat(
    ctx: click.Context,
    names: tuple[str, ...],
    scenario: str,
    max_messages: int,
) -> None:
    """Simulate a group chat between sisters.

    NAMES are the sister names (at least 2).
    """
    if len(names) < 2:
        click.echo("Error: Need at least 2 sisters for a group chat.", err=True)
        sys.exit(1)

    storage_path = ctx.obj.get("storage_path")
    storage = SisterStorage(storage_path)

    sisters = []
    for name in names:
        profile = storage.load_profile(name)
        if profile is None:
            click.echo(f"Error: No profile found for '{name}'.", err=True)
            sys.exit(1)
        sisters.append(profile)

    sim = GroupChatSimulator()
    messages = sim.simulate(sisters, scenario, max_messages=max_messages)

    click.echo(f"\n--- Group Chat: {scenario} ---\n")
    for msg in messages:
        prefix = "(reaction) " if msg.get("is_reaction") else ""
        click.echo(f"  {msg['author']}: {prefix}{msg['content']}")
    click.echo(f"\n--- {len(messages)} messages ---\n")


@cli.command("list")
@click.pass_context
def list_sisters(ctx: click.Context) -> None:
    """List all distilled sisters."""
    storage_path = ctx.obj.get("storage_path")
    storage = SisterStorage(storage_path)
    names = storage.list_sisters()

    if not names:
        click.echo("No sisters distilled yet. Run 'distill' to get started.")
        return

    click.echo(f"\nDistilled Sisters ({len(names)}):\n")
    for name in names:
        summary = storage.get_sister_summary(name)
        if summary:
            click.echo(
                f"  {summary['emoji']} {summary['name']} "
                f"({summary['archetype']}) - "
                f"{summary['data_points']} data points"
            )
        else:
            click.echo(f"  {name}")
    click.echo()


@cli.command()
@click.argument("name")
@click.option("--json-output", "-j", is_flag=True, help="Output raw JSON.")
@click.option("--markdown", "-m", is_flag=True, help="Output Markdown profile.")
@click.option("--confidence", is_flag=True, help="Show confidence breakdown.")
@click.pass_context
def show(
    ctx: click.Context,
    name: str,
    json_output: bool,
    markdown: bool,
    confidence: bool,
) -> None:
    """Show a sister's profile.

    NAME is the sister's name.
    """
    storage_path = ctx.obj.get("storage_path")
    storage = SisterStorage(storage_path)
    profile = storage.load_profile(name)

    if profile is None:
        click.echo(f"Error: No profile found for '{name}'.", err=True)
        sys.exit(1)

    if json_output:
        click.echo(json.dumps(profile, indent=2, ensure_ascii=False))
        return

    if markdown:
        from src.profile.builder import ProfileBuilder
        builder = ProfileBuilder()
        click.echo(builder.to_markdown(profile))
        return

    # Default: summary view
    meta = profile.get("meta", {})
    archetype = profile.get("archetype", {})

    click.echo(f"\n{'=' * 50}")
    click.echo(f"  {meta.get('name', name)} {archetype.get('emoji', '')}")
    click.echo(f"  {archetype.get('name', 'Undetermined')}")
    click.echo(f"{'=' * 50}")
    click.echo(f"  Data points: {meta.get('data_point_count', 0)}")
    click.echo(f"  Sources: {', '.join(meta.get('sources_used', []))}")
    click.echo(f"  Last updated: {meta.get('last_updated', 'never')}")

    if archetype.get("description"):
        click.echo(f"\n  {archetype['description'][:200]}...")

    if confidence:
        distiller = SisterDistiller(name, storage_path=storage_path)
        conf = distiller.get_confidence_summary()
        click.echo("\n  Confidence by dimension:")
        for dim, score in sorted(conf.items()):
            bar = _confidence_bar(score)
            click.echo(f"    {dim}: {bar} {score:.0%}")

    click.echo()


def _confidence_bar(value: float, width: int = 10) -> str:
    """Render a text-based confidence bar."""
    filled = round(value * width)
    return "[" + "=" * filled + "-" * (width - filled) + "]"


if __name__ == "__main__":
    cli()

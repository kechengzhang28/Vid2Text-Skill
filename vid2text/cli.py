import sys
import tempfile
from pathlib import Path

import click

from . import __version__, asr, downloader, transcoder
from .errors import Vid2TextError


@click.command()
@click.argument("url", required=False)
@click.option("--version", "show_version", is_flag=True, default=False, help="显示版本")
@click.option(
    "-o",
    "--output",
    "output",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help="将转写文本写入该文件（推荐）。STDOUT 仅回显文件绝对路径，避免长文本被调用方截断。",
)
def main_entry(url: str, show_version: bool, output: Path | None) -> None:
    """从 B站视频链接提取音频并转写为纯文本。"""
    if show_version:
        click.echo(f"vid2text {__version__}")
        return
    if not url:
        click.echo("使用: vid2text <B站链接或BV号> [-o 文件]", err=True)
        sys.exit(1)
    try:
        with tempfile.TemporaryDirectory() as tmp:
            workdir = Path(tmp)
            audio = downloader.download(url, workdir)
            wav = transcoder.transcode(audio, workdir)
            text = asr.transcribe(wav)
        if output:
            output_path = output.expanduser().resolve()
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(text, encoding="utf-8")
            click.echo(str(output_path))
        else:
            click.echo(text)
    except Vid2TextError as e:
        click.echo(str(e), err=True)
        sys.exit(e.exit_code)


if __name__ == "__main__":
    main_entry()

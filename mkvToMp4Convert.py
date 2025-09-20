import os
import subprocess
import sys
from pathlib import Path

def mkv_to_mp4(input_path: str, output_path: str = None):
    """
    Converts video from MKV to MP4 using ffmpeg.
    If output_path is not specified, creates a file with the same name but with .mp4 extension
    """
    input_path = Path(input_path)
    if output_path is None:
        output_path = input_path.with_suffix('.mp4')
    else:
        output_path = Path(output_path)

    # ffmpeg command: copy streams without re-encoding
    cmd = [
        'ffmpeg',
        '-i', str(input_path),
        '-c', 'copy',   # copy streams without re-encoding
        '-movflags', '+faststart',  # optimization for streaming
        str(output_path)
    ]

    try:
        subprocess.run(cmd, check=True)
        print(f'✅ Conversion completed: {output_path}')
    except subprocess.CalledProcessError as e:
        print(f'Error during conversion: {e}')

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python mkv_to_mp4.py input.mkv [output.mp4]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    mkv_to_mp4(input_file, output_file)

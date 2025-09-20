# MKV to MP4 Converter

A simple Python script that converts video files from MKV format to MP4 format using FFmpeg.

## Features

- **Fast conversion**: Uses stream copying without re-encoding for maximum speed
- **Streaming optimization**: Adds faststart flag for better web streaming compatibility
- **Flexible output**: Automatically generates output filename if not specified
- **Error handling**: Provides clear error messages for troubleshooting

## Requirements

- Python 3.6+
- FFmpeg installed on your system

### Installing FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [FFmpeg official website](https://ffmpeg.org/download.html) or use package managers like Chocolatey:
```bash
choco install ffmpeg
```

## Usage

### Basic Usage
```bash
python mkvToMp4Convert.py input.mkv
```
This will create `input.mp4` in the same directory.

### Specify Output File
```bash
python mkvToMp4Convert.py input.mkv output.mp4
```

## How It Works

The script uses FFmpeg with the following parameters:
- `-c copy`: Copies video and audio streams without re-encoding (preserves quality and speed)
- `-movflags +faststart`: Optimizes the MP4 file for web streaming by moving metadata to the beginning

## Examples

```bash
# Convert a single file
python mkvToMp4Convert.py movie.mkv

# Convert with custom output name
python mkvToMp4Convert.py movie.mkv converted_movie.mp4

# Convert multiple files (using shell)
for file in *.mkv; do python mkvToMp4Convert.py "$file"; done
```

## Error Handling

The script will display error messages if:
- FFmpeg is not installed or not found in PATH
- Input file doesn't exist or is corrupted
- Output directory doesn't exist or is not writable
- FFmpeg encounters an error during conversion

## Notes

- This converter preserves the original quality since it doesn't re-encode the video
- The conversion is typically very fast as it only copies the streams
- Some MKV files with certain codecs might not be directly compatible with MP4 container format
- For maximum compatibility, you might need to re-encode instead of copying streams

## License

This project is open source and available under the MIT License.

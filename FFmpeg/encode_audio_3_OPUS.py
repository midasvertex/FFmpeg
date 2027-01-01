print("Midas' Encode CLI | Audio | OPUS")

import os
import re
import shutil
import subprocess
import sys

if not shutil.which("ffmpeg"):
    print("FFmpeg is not in the PATH.")
    input("\nPress \"Enter\" to exit…")
    sys.exit(1)

def directory():
    return os.path.dirname(os.path.realpath(__file__))

def sort_algorithm(string):
    return [int(part) if part.isdigit() else part.lower()
            for part in re.split(r"(\d+)", string)]

base_path = directory()
input_folder = os.path.join(base_path, "Input")
output_folder = os.path.join(base_path, "Output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)

valueAudio1 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "16k",
                "-ar", "16000",
                "-ac", "1",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "voip",
                "-apply_phase_inv", "true",
]
valueAudio2 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "24k",
                "-ar", "24000",
                "-ac", "1",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "voip",
                "-apply_phase_inv", "true",
]
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "32k",
                "-ar", "48000",
                "-ac", "1",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "audio",
                "-apply_phase_inv", "true",
]
valueAudio4 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "48k",
                "-ar", "48000",
                "-ac", "1",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "audio",
                "-apply_phase_inv", "true",
]
valueAudio5 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "64k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "audio",
                "-apply_phase_inv", "true",
]
valueAudio6 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "96k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "flt",
                "-compression_level", "10",
                "-frame_duration", "20",
                "-vbr", "on",
                "-application", "audio",
                "-apply_phase_inv", "true",
]
while True:
    print("\nSelect the \"Audio\" specification:")
    print("1. 16 kbps — 16000 Hz — 1/0")
    print("2. 24 kbps — 24000 Hz — 1/0")
    print("3. 32 kbps — 48000 Hz — 1/0")
    print("4. 48 kbps — 48000 Hz — 1/0")
    print("5. 64 kbps — 48000 Hz — 2/0")
    print("6. 96 kbps — 48000 Hz — 2/0")
    value = input().strip()
    if value == "1":
        valueAudio = valueAudio1
        break
    if value == "2":
        valueAudio = valueAudio2
        break
    if value == "3":
        valueAudio = valueAudio3
        break
    if value == "4":
        valueAudio = valueAudio4
        break
    if value == "5":
        valueAudio = valueAudio5
        break
    if value == "6":
        valueAudio = valueAudio6
        break
    else:
        print("Invalid \"Audio\" specification.")

def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".wav", ".flac", ".mp3", ".m4a", ".ogg")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".m4a")
            command = [
                "ffmpeg",
                "-hide_banner",
                "-nostdin",
                "-y",
                # Decode
                "-i",
                input_path,
                # Metadata (1)
                "-flags", "+bitexact",
                "-fflags", "+bitexact",
                # Metadata (2)
                "-map_metadata", "-1",
                # Metadata (3)
                "-map_metadata:g", "-1",
                "-map_metadata:s", "-1",
                # Metadata (4)
                "-metadata:s", "handler_name=",
                "-metadata:s", "encoder=",
                # Metadata (5)
                "-map_chapters", "-1",
                # Encode
                *valueAudio,
                "-movflags", "+faststart",
                "-f", "mp4",
                output_path
            ]
            print(flush=True)
            subprocess.run(command, check=False)
    input("\nPress \"Enter\" to exit…")

if __name__ == "__main__":
    encode()

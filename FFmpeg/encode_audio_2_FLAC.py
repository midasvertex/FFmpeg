print("Midas' Encode CLI | Audio | FLAC")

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
                "-c:a", "flac",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "s16",
                "-compression_level", "12",
                "-lpc_type", "3",
                "-lpc_passes", "2",
                "-lpc_coeff_precision", "15",
                "-exact_rice_parameters", "true",
                "-prediction_order_method", "search",
]
valueAudio2 = [
                "-map", "0:a:0",
                "-c:a", "flac",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "s32",
                "-compression_level", "12",
                "-lpc_type", "3",
                "-lpc_passes", "2",
                "-lpc_coeff_precision", "15",
                "-exact_rice_parameters", "true",
                "-prediction_order_method", "search",
]
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "flac",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s16",
                "-compression_level", "12",
                "-lpc_type", "3",
                "-lpc_passes", "2",
                "-lpc_coeff_precision", "15",
                "-exact_rice_parameters", "true",
                "-prediction_order_method", "search",
]
valueAudio4 = [
                "-map", "0:a:0",
                "-c:a", "flac",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s32",
                "-compression_level", "12",
                "-lpc_type", "3",
                "-lpc_passes", "2",
                "-lpc_coeff_precision", "15",
                "-exact_rice_parameters", "true",
                "-prediction_order_method", "search",
]
while True:
    print("\nSelect the \"Audio\" specification:")
    print("1. 44100 Hz — 16-bit")
    print("2. 44100 Hz — 24-bit")
    print("3. 48000 Hz — 16-bit")
    print("4. 48000 Hz — 24-bit")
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
    else:
        print("Invalid \"Audio\" specification.")

def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".wav", ".flac", ".mp3", ".m4a", ".ogg")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".flac")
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
                "-write_header", "1",
                "-f", "flac",
                output_path
            ]
            print(flush=True)
            subprocess.run(command, check=False)
    input("\nPress \"Enter\" to exit…")

if __name__ == "__main__":
    encode()

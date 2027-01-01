print("Midas' Encode CLI | Photo | JPEG")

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

while True:
    try:
        print("\nSelect the \"Profile\" specification:")
        valueProfile = input().strip()
        value = valueProfile.split()
        if len(value) != 2:
            raise ValueError
        if not re.fullmatch(r"(?:-1|-2|[0-9]+)", value[0]):
            raise ValueError
        if not re.fullmatch(r"(?:-1|-2|[0-9]+)", value[1]):
            raise ValueError
        valueScaleA, valueScaleB = map(int, value)
        if not (valueScaleA in (-1, -2) or 8 <= valueScaleA <= 15360):
            raise ValueError
        if not (valueScaleB in (-1, -2) or 8 <= valueScaleB <= 15360):
            raise ValueError
        print("\033[1A\033[2K", end="")
        print(f"{valueScaleA}×{valueScaleB}")
        break
    except ValueError:
        print("Invalid \"Profile\" specification.")

while True:
    try:
        print("\nSelect the \"Quality\" specification:")
        valueQuality = input().strip()
        value = valueQuality
        if not re.fullmatch(r"[0-9]+", value):
            raise ValueError
        value = int(value)
        if not (1 <= value <= 10):
            raise ValueError
        valueQuality = str(value)
        print("\033[1A\033[2K", end="")
        print(f"{valueQuality}")
        break
    except ValueError:
        print("Invalid \"Quality\" specification.")

valuePhoto0 = [
                "-vf", f"scale=w={valueScaleA}:h={valueScaleB}:flags=lanczos,setsar=1/1",
]
valuePhoto1 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv420p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
valuePhoto2 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv422p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
valuePhoto3 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv444p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
while True:
    print("\nSelect the \"Photo\" specification:")
    print("0. (no color remapping)")
    print("1. YUV 4:2:0")
    print("2. YUV 4:2:2")
    print("3. YUV 4:4:4")
    value = input().strip()
    if value == "0":
        valuePhoto = valuePhoto0
        break
    if value == "1":
        valuePhoto = valuePhoto1
        break
    if value == "2":
        valuePhoto = valuePhoto2
        break
    if value == "3":
        valuePhoto = valuePhoto3
        break
    else:
        print("Invalid \"Photo\" specification.")

def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".avif")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".jpeg")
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
                *valuePhoto,
                "-map", "0:v:0",
                "-c:v", "mjpeg",
                "-q:v", f"{valueQuality}",
                "-qmin", "1",
                "-huffman", "optimal",
                "-intra_dc_precision", "0",
                "-framerate", "1",
                "-update", "1",
                "-f", "image2",
                output_path
            ]
            print(flush=True)
            subprocess.run(command, check=False)
    input("\nPress \"Enter\" to exit…")

if __name__ == "__main__":
    encode()

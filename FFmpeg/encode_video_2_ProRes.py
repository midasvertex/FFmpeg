print("Midas' Encode CLI | Video | ProRes")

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
        if len(value) != 3:
            raise ValueError
        if not re.fullmatch(r"(?:-1|-2|[0-9]+)", value[0]):
            raise ValueError
        if not re.fullmatch(r"(?:-1|-2|[0-9]+)", value[1]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[2]):
            raise ValueError
        valueScaleA, valueScaleB, valueFrame = map(int, value)
        if not (valueScaleA in (-1, -2) or 16 <= valueScaleA <= 7680):
            raise ValueError
        if not (valueScaleB in (-1, -2) or 16 <= valueScaleB <= 7680):
            raise ValueError
        if not (10 <= valueFrame <= 120 and valueFrame % 2 == 0):
            raise ValueError
        print("\033[1A\033[2K", end="")
        print(f"{valueScaleA}×{valueScaleB}@{valueFrame}")
        break
    except ValueError:
        print("Invalid \"Profile\" specification.")

valueControl1 = [
    [
                "-profile:v", "4444xq",
    ],
    [
                "-pix_fmt", "yuv444p10le",
                "-alpha_bits", "0",
    ],
]
valueControl2 = [
    [
                "-profile:v", "4444",
    ],
    [
                "-pix_fmt", "yuv444p10le",
                "-alpha_bits", "0",
    ],
]
valueControl3 = [
    [
                "-profile:v", "hq",
    ],
    [
                "-pix_fmt", "yuv422p10le",
                "-alpha_bits", "0",
    ],
]
valueControl4 = [
    [
                "-profile:v", "standard",
    ],
    [
                "-pix_fmt", "yuv422p10le",
                "-alpha_bits", "0",
    ],
]
valueControl5 = [
    [
                "-profile:v", "lt",
    ],
    [
                "-pix_fmt", "yuv422p10le",
                "-alpha_bits", "0",
    ],
]
valueControl6 = [
    [
                "-profile:v", "proxy",
    ],
    [
                "-pix_fmt", "yuv422p10le",
                "-alpha_bits", "0",
    ],
]
while True:
    print("\nSelect the \"Control\" specification:")
    print("1. Tier \"A\" — 444 XQ")
    print("2. Tier \"B\" — 444")
    print("3. Tier \"C\" — 422 HQ")
    print("4. Tier \"D\" — 422")
    print("5. Tier \"E\" — 422 LT")
    print("6. Tier \"F\" — Proxy")
    value = input().strip()
    if value == "1":
        valueControl = valueControl1
        break
    if value == "2":
        valueControl = valueControl2
        break
    if value == "3":
        valueControl = valueControl3
        break
    if value == "4":
        valueControl = valueControl4
        break
    if value == "5":
        valueControl = valueControl5
        break
    if value == "6":
        valueControl = valueControl6
        break
    else:
        print("Invalid \"Control\" specification.")

valueVideo0 = [
                "-vf", f"scale=w={valueScaleA}:h={valueScaleB}:flags=lanczos,setsar=1/1",
]
valueVideo1 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv420p:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo2 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv420p10le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo3 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv420p10le:range=tv:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valueVideo4 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv422p:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo5 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv422p10le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo6 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv422p10le:range=tv:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valueVideo7 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv444p:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo8 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv444p10le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo9 = [
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:upscaler=lanczos:downscaler=lanczos:fit_mode=fill:reset_sar=true:dithering=none:format=yuv444p10le:range=tv:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
while True:
    print("\nSelect the \"Video\" specification:")
    print("0. (no color remapping)")
    print("1. YUV 4:2:0 — SDR")
    print("2. YUV 4:2:0 — SDR (10-bit)")
    print("3. YUV 4:2:0 — HDR (10-bit)")
    print("4. YUV 4:2:2 — SDR")
    print("5. YUV 4:2:2 — SDR (10-bit)")
    print("6. YUV 4:2:2 — HDR (10-bit)")
    print("7. YUV 4:4:4 — SDR")
    print("8. YUV 4:4:4 — SDR (10-bit)")
    print("9. YUV 4:4:4 — HDR (10-bit)")
    value = input().strip()
    if value == "0":
        valueVideo = valueVideo0
        break
    if value == "1":
        valueVideo = valueVideo1
        break
    if value == "2":
        valueVideo = valueVideo2
        break
    if value == "3":
        valueVideo = valueVideo3
        break
    if value == "4":
        valueVideo = valueVideo4
        break
    if value == "5":
        valueVideo = valueVideo5
        break
    if value == "6":
        valueVideo = valueVideo6
        break
    if value == "7":
        valueVideo = valueVideo7
        break
    if value == "8":
        valueVideo = valueVideo8
        break
    if value == "9":
        valueVideo = valueVideo9
        break
    else:
        print("Invalid \"Video\" specification.")

valueAudio0 = [
                "-an",
]
valueAudio1 = [
                "-map", "0:a:0",
                "-c:a", "pcm_s16le",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s16",
]
valueAudio2 = [
                "-map", "0:a:0",
                "-c:a", "pcm_s24le",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "pcm_f32le",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "flt",
]
while True:
    print("\nSelect the \"Audio\" specification:")
    print("0. (no audio inclusion)")
    print("1. PCM — 16-bit")
    print("2. PCM — 24-bit")
    print("3. PCM — 32-bit")
    value = input().strip()
    if value == "0":
        valueAudio = valueAudio0
        break
    if value == "1":
        valueAudio = valueAudio1
        break
    if value == "2":
        valueAudio = valueAudio2
        break
    if value == "3":
        valueAudio = valueAudio3
        break
    else:
        print("Invalid \"Audio\" specification.")

def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".mp4", ".mov", ".mkv")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".mov")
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
                *valueVideo,
                "-r", f"{valueFrame}",
                "-g", "1",
                "-keyint_min", "1",
                "-map", "0:v:0",
                "-c:v", "prores_ks",
                *valueControl[0],
                *valueControl[1],
                "-quant_mat", "auto",
                "-bits_per_mb", "0",
                "-mbs_per_slice", "8",
                "-vendor", "apl0",
                *valueAudio,
                "-movflags", "+faststart",
                "-f", "mov",
                output_path
            ]
            print(flush=True)
            subprocess.run(command, check=False)
    input("\nPress \"Enter\" to exit…")

if __name__ == "__main__":
    encode()

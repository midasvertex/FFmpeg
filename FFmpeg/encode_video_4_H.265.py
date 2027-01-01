print("Midas' Encode CLI | Video | H.265")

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

while True:
    try:
        print("\nSelect the \"Quality\" specification:")
        valueQuality = input().strip()
        value = valueQuality
        if not re.fullmatch(r"[0-9]+", value):
            raise ValueError
        value = int(value)
        if not (0 <= value <= 50):
            raise ValueError
        valueQuality = str(value)
        print("\033[1A\033[2K", end="")
        print(f"{valueQuality}")
        break
    except ValueError:
        print("Invalid \"Quality\" specification.")

while True:
    print("\nSelect the \"Process\" specification:")
    print("1. Tier \"A\" — [-preset veryslow]")
    print("2. Tier \"B\" — [-preset slow]")
    print("3. Tier \"C\" — [-preset medium]")
    print("4. Tier \"D\" — [-preset fast]")
    value = input().strip()
    if value == "1":
        valueProcess = "veryslow"
        break
    if value == "2":
        valueProcess = "slow"
        break
    if value == "3":
        valueProcess = "medium"
        break
    if value == "4":
        valueProcess = "fast"
        break
    else:
        print("Invalid \"Process\" specification.")

valueControl1 = [
    [
                "-r", f"{valueFrame}",
    ],
    [
                "-crf", f"{valueQuality}",
    ],
    [
                "-x265-params", "no-info=1",
    ],
]
valueControl2 = [
    [
                "-r", f"{valueFrame}",
                "-g", str(int(valueFrame * 2)),
                "-keyint_min", str(int(valueFrame * 2)),
    ],
    [
                "-crf", f"{valueQuality}",
    ],
    [
                "-x265-params", "no-info=1:open-gop=0:no-scenecut=1:repeat-headers=1",
    ],
]
valueControl3 = [
    [
                "-r", f"{valueFrame}",
                "-g", str(int(valueFrame / 2)),
                "-keyint_min", str(int(valueFrame / 2)),
    ],
    [
                "-crf", f"{valueQuality}",
    ],
    [
                "-x265-params", "no-info=1:open-gop=0:no-scenecut=1:repeat-headers=1",
    ],
]
valueControl4 = [
    [
                "-r", f"{valueFrame}",
    ],
    [
                "-crf", "0",
    ],
    [
                "-x265-params", "no-info=1:lossless=1",
    ],
]
while True:
    print("\nSelect the \"Control\" specification:")
    print("1. Adaptive GOP")
    print("2. Standard GOP (×2)")
    print("3. Standard GOP (÷2)")
    print("4. Lossless")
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
valueAudio2 = [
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
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "128k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio4 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "192k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio5 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "256k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio6 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "384k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio7 = [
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
valueAudio8 = [
                "-map", "0:a:0",
                "-c:a", "pcm_s24le",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio9 = [
                "-map", "0:a:0",
                "-c:a", "pcm_f32le",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "flt",
]
while True:
    print("\nSelect the \"Audio\" specification:")
    print("0. (no audio inclusion)")
    print("1. Opus — 64 kbps")
    print("2. Opus — 96 kbps")
    print("3. AAC-LC — 128 kbps")
    print("4. AAC-LC — 192 kbps")
    print("5. AAC-LC — 256 kbps")
    print("6. AAC-LC — 384 kbps")
    print("7. FLAC — 24-bit")
    print("8. PCM — 24-bit")
    print("9. PCM — 32-bit")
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
    if value == "4":
        valueAudio = valueAudio4
        break
    if value == "5":
        valueAudio = valueAudio5
        break
    if value == "6":
        valueAudio = valueAudio6
        break
    if value == "7":
        valueAudio = valueAudio7
        break
    if value == "8":
        valueAudio = valueAudio8
        break
    if value == "9":
        valueAudio = valueAudio9
        break
    else:
        print("Invalid \"Audio\" specification.")

def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".mp4", ".mov", ".mkv")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".mp4")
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
                *valueControl[0],
                "-map", "0:v:0",
                "-c:v", "libx265",
                "-preset", f"{valueProcess}",
                "-b:v", "0",
                *valueControl[1],
                *valueControl[2],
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

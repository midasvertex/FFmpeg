print("Midas' Encode CLI | Audio | AAC-LC")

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
                "-c:a", "aac",
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio2 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "160k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "192k",
                "-ar", "44100",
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
                "-b:a", "256k",
                "-ar", "44100",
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
                "-b:a", "320k",
                "-ar", "44100",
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
                "-c:a", "aac",
                "-b:a", "320k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio8 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "384k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio9 = [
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
while True:
    print("\nSelect the \"Audio\" specification:")
    print("1. 128 kbps — 44100 Hz")
    print("2. 160 kbps — 44100 Hz")
    print("3. 192 kbps — 44100 Hz")
    print("4. 256 kbps — 44100 Hz")
    print("5. 256 kbps — 48000 Hz")
    print("6. 320 kbps — 44100 Hz")
    print("7. 320 kbps — 48000 Hz")
    print("8. 384 kbps — 44100 Hz")
    print("9. 384 kbps — 48000 Hz")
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

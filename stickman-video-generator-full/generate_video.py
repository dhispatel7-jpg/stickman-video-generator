#!/usr/bin/env python3
import os
import sys
import json
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from script_generator import generate_script
from voice_generator import generate_voice
from animation import generate_animation
from ffmpeg_utils import render_video


def load_episode(episode_number):
    script_path = f"episode_{episode_number:02d}_script.txt"
    if os.path.exists(script_path):
        print(f"[INFO] Loading script from {script_path}")
        with open(script_path, "r", encoding="utf-8") as f:
            return f.read()
    else:
        print(f"[INFO] Generating new script for Episode {episode_number:02d}")
        return generate_script(episode_number)


def main():
    print("=" * 60)
    print("Stickman Video Generator - Main Automation")
    print("=" * 60)
    episode_num = 1
    print(f"Processing Episode {episode_num:02d}")

    print("\n[1/4] Generating script...")
    script = load_episode(episode_num)
    print(f"   Script length: {len(script)} characters")

    print("\n[2/4] Generating voice...")
    voice_file = generate_voice(script, episode_num)
    print(f"   Voice file: {voice_file}")

    print("\n[3/4] Generating animation...")
    animation_data = generate_animation(episode_num)
    print(f"   Animation data prepared")

    print("\n[4/4] Rendering final video...")
    output_file = render_video(episode_num, voice_file, animation_data)
    print(f"Video rendered: {output_file}")
    print("=" * 60)
    print("Episode complete! Video saved in outputs/ folder.")
    print("=" * 60)


if __name__ == "__main__":
    main()

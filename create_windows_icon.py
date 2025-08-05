#!/usr/bin/env python3
"""
Create Windows ICO file from PNG
"""

from PIL import Image
import os

def create_windows_ico():
    """Create Windows ICO file from the 512x512 PNG"""
    # Use the macOS 512x512 icon as source
    source_path = 'macos/Runner/Assets.xcassets/AppIcon.appiconset/app_icon_512.png'
    output_path = 'windows/runner/resources/app_icon.ico'
    
    if not os.path.exists(source_path):
        print(f"Error: Source file {source_path} not found")
        return False
    
    try:
        # Open the source PNG
        img = Image.open(source_path)
        
        # Create multiple sizes for the ICO file
        sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        
        # Create resized versions
        icons = []
        for size in sizes:
            resized = img.resize(size, Image.Resampling.LANCZOS)
            icons.append(resized)
        
        # Save as ICO with multiple sizes
        img.save(output_path, format='ICO', sizes=[(icon.width, icon.height) for icon in icons])
        
        print(f"Successfully created Windows icon: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error creating Windows ICO: {e}")
        return False

if __name__ == "__main__":
    create_windows_ico()
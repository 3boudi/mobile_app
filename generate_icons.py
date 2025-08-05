#!/usr/bin/env python3
"""
AI Student App Icon Generator
Generates all required icon sizes for Flutter app platforms
"""

import os
import math
from PIL import Image, ImageDraw

def create_gradient_background(size):
    """Create a radial gradient background"""
    image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # Create radial gradient effect by drawing concentric circles
    center = size // 2
    max_radius = size // 2
    
    for i in range(max_radius, 0, -1):
        # Interpolate between two colors: #667eea to #764ba2
        ratio = i / max_radius
        r = int(102 + (118 - 102) * ratio)  # 667eea to 764ba2
        g = int(126 + (75 - 126) * ratio)
        b = int(234 + (162 - 234) * ratio)
        
        draw.ellipse([center - i, center - i, center + i, center + i], 
                    fill=(r, g, b, 255))
    
    return image

def draw_lightbulb_icon(size):
    """Draw the AI lightbulb icon with neural network"""
    image = create_gradient_background(size)
    draw = ImageDraw.Draw(image)
    
    # Scale factors
    scale = size / 512.0
    
    # Lightbulb parameters
    bulb_center_x = size // 2
    bulb_center_y = int(size // 2 - size * 0.05)
    bulb_radius = int(size * 0.15)
    
    # Draw lightbulb body (circle with white outline)
    line_width = max(1, int(size * 0.02))
    
    # Lightbulb body fill
    draw.ellipse([bulb_center_x - bulb_radius, bulb_center_y - bulb_radius,
                  bulb_center_x + bulb_radius, bulb_center_y + bulb_radius],
                 fill=(255, 255, 255, 25), outline=(255, 255, 255, 255), width=line_width)
    
    # Lightbulb base (rectangle)
    base_width = int(bulb_radius * 1.2)
    base_height = int(size * 0.08)
    base_x = bulb_center_x - base_width // 2
    base_y = bulb_center_y + bulb_radius - base_height // 2
    
    draw.rectangle([base_x, base_y, base_x + base_width, base_y + base_height],
                   fill=(255, 255, 255, 50), outline=(255, 255, 255, 255), width=line_width)
    
    # Neural network nodes inside bulb
    nodes = [
        (bulb_center_x - int(bulb_radius * 0.5), bulb_center_y - int(bulb_radius * 0.3)),
        (bulb_center_x + int(bulb_radius * 0.5), bulb_center_y - int(bulb_radius * 0.3)),
        (bulb_center_x - int(bulb_radius * 0.3), bulb_center_y),
        (bulb_center_x + int(bulb_radius * 0.3), bulb_center_y),
        (bulb_center_x, bulb_center_y),
        (bulb_center_x - int(bulb_radius * 0.4), bulb_center_y + int(bulb_radius * 0.4)),
        (bulb_center_x + int(bulb_radius * 0.4), bulb_center_y + int(bulb_radius * 0.4))
    ]
    
    # Draw connections
    connections = [
        (0, 2), (0, 4), (1, 3), (1, 4),
        (2, 4), (3, 4), (4, 5), (4, 6),
        (2, 5), (3, 6)
    ]
    
    connection_width = max(1, int(size * 0.008))
    for from_idx, to_idx in connections:
        draw.line([nodes[from_idx], nodes[to_idx]], 
                  fill=(255, 235, 59, 255), width=connection_width)
    
    # Draw nodes
    node_radius = max(2, int(size * 0.012))
    for i, (x, y) in enumerate(nodes):
        if i == 4:  # Center node - make it bigger and brighter
            center_radius = max(3, int(size * 0.018))
            draw.ellipse([x - center_radius, y - center_radius,
                         x + center_radius, y + center_radius],
                        fill=(255, 235, 59, 255))
        else:
            draw.ellipse([x - node_radius, y - node_radius,
                         x + node_radius, y + node_radius],
                        fill=(255, 235, 59, 255))
    
    return image

def create_icon_directories():
    """Create all necessary directories for icons"""
    directories = [
        'android/app/src/main/res/mipmap-mdpi',
        'android/app/src/main/res/mipmap-hdpi',
        'android/app/src/main/res/mipmap-xhdpi',
        'android/app/src/main/res/mipmap-xxhdpi',
        'android/app/src/main/res/mipmap-xxxhdpi',
        'ios/Runner/Assets.xcassets/AppIcon.appiconset',
        'macos/Runner/Assets.xcassets/AppIcon.appiconset',
        'web/icons',
        'web',
        'windows/runner/resources'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def generate_all_icons():
    """Generate all required icon sizes"""
    create_icon_directories()
    
    # Icon specifications: (filename, size, path)
    icons = [
        # Android icons
        ('ic_launcher.png', 48, 'android/app/src/main/res/mipmap-mdpi/'),
        ('ic_launcher.png', 72, 'android/app/src/main/res/mipmap-hdpi/'),
        ('ic_launcher.png', 96, 'android/app/src/main/res/mipmap-xhdpi/'),
        ('ic_launcher.png', 144, 'android/app/src/main/res/mipmap-xxhdpi/'),
        ('ic_launcher.png', 192, 'android/app/src/main/res/mipmap-xxxhdpi/'),
        
        # iOS icons
        ('Icon-App-20x20@1x.png', 20, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-20x20@2x.png', 40, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-20x20@3x.png', 60, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-29x29@1x.png', 29, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-29x29@2x.png', 58, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-29x29@3x.png', 87, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-40x40@1x.png', 40, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-40x40@2x.png', 80, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-40x40@3x.png', 120, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-60x60@2x.png', 120, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-60x60@3x.png', 180, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-76x76@1x.png', 76, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-76x76@2x.png', 152, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-83.5x83.5@2x.png', 167, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('Icon-App-1024x1024@1x.png', 1024, 'ios/Runner/Assets.xcassets/AppIcon.appiconset/'),
        
        # macOS icons
        ('app_icon_16.png', 16, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_32.png', 32, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_64.png', 64, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_128.png', 128, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_256.png', 256, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_512.png', 512, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        ('app_icon_1024.png', 1024, 'macos/Runner/Assets.xcassets/AppIcon.appiconset/'),
        
        # Web icons
        ('Icon-192.png', 192, 'web/icons/'),
        ('Icon-512.png', 512, 'web/icons/'),
        ('Icon-maskable-192.png', 192, 'web/icons/'),
        ('Icon-maskable-512.png', 512, 'web/icons/'),
        ('favicon.png', 32, 'web/'),
    ]
    
    print("Generating AI Student App icons...")
    
    for filename, size, path in icons:
        print(f"Creating {filename} ({size}x{size})")
        icon = draw_lightbulb_icon(size)
        
        # Ensure directory exists
        os.makedirs(path, exist_ok=True)
        
        # Save the icon
        full_path = os.path.join(path, filename)
        icon.save(full_path, 'PNG')
    
    print(f"Successfully generated {len(icons)} icons!")
    print("\nIcons created for:")
    print("✓ Android (5 densities)")
    print("✓ iOS (15 sizes)")
    print("✓ macOS (7 sizes)")
    print("✓ Web (4 icons + favicon)")

if __name__ == "__main__":
    try:
        generate_all_icons()
    except ImportError:
        print("Error: PIL (Pillow) is required. Install it with: pip install Pillow")
    except Exception as e:
        print(f"Error generating icons: {e}")
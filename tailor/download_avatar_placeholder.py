"""
Download Avatar Placeholder Script
Generates a simple SVG avatar placeholder for testing
"""

import os
from pathlib import Path

def create_avatar_placeholder():
    """Create an SVG avatar placeholder"""
    
    # Create images directory if it doesn't exist
    images_dir = Path(__file__).parent / "static" / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    
    avatar_path = images_dir / "avatar.png"
    
    # Create SVG content
    svg_content = '''<svg width="500" height="500" xmlns="http://www.w3.org/2000/svg">
    <!-- Background -->
    <defs>
        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#1a1f35;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#2a3241;stop-opacity:1" />
        </linearGradient>
        <linearGradient id="glowGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#00f2fe;stop-opacity:0.8" />
            <stop offset="50%" style="stop-color:#4361ee;stop-opacity:0.6" />
            <stop offset="100%" style="stop-color:#ff007f;stop-opacity:0.8" />
        </linearGradient>
        <radialGradient id="visorGrad" cx="50%" cy="50%" r="50%">
            <stop offset="0%" style="stop-color:#4361ee;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#00f2fe;stop-opacity:0.7" />
        </radialGradient>
    </defs>
    
    <!-- Background circle -->
    <circle cx="250" cy="250" r="250" fill="url(#bgGrad)"/>
    
    <!-- Outer glow -->
    <circle cx="250" cy="250" r="230" fill="none" stroke="url(#glowGrad)" stroke-width="4" opacity="0.4"/>
    <circle cx="250" cy="250" r="210" fill="none" stroke="url(#glowGrad)" stroke-width="2" opacity="0.3"/>
    
    <!-- Head -->
    <ellipse cx="250" cy="200" rx="90" ry="100" fill="#2a3241" stroke="#00f2fe" stroke-width="3"/>
    
    <!-- Hair (purple streaks) -->
    <path d="M 160 170 Q 150 200, 140 250" stroke="#b565d8" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.8"/>
    <path d="M 340 170 Q 350 200, 360 250" stroke="#b565d8" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.8"/>
    <path d="M 180 160 Q 170 190, 165 230" stroke="#d896ff" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.6"/>
    <path d="M 320 160 Q 330 190, 335 230" stroke="#d896ff" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.6"/>
    
    <!-- VR Visor/Goggles -->
    <rect x="170" y="180" width="160" height="55" rx="15" fill="url(#visorGrad)" opacity="0.9"/>
    <rect x="175" y="185" width="150" height="45" rx="12" fill="#00f2fe" opacity="0.3"/>
    
    <!-- Visor details (circuit patterns) -->
    <path d="M 200 200 L 215 200 L 215 210 L 225 210" stroke="#00f2fe" stroke-width="1.5" fill="none" opacity="0.7"/>
    <path d="M 300 200 L 285 200 L 285 210 L 275 210" stroke="#ff007f" stroke-width="1.5" fill="none" opacity="0.7"/>
    <circle cx="225" cy="210" r="2" fill="#00f2fe"/>
    <circle cx="275" cy="210" r="2" fill="#ff007f"/>
    
    <!-- Antennas/Head accessories -->
    <rect x="185" y="140" width="12" height="35" rx="6" fill="#ff007f" opacity="0.8"/>
    <circle cx="191" cy="135" r="8" fill="#00f2fe">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="2s" repeatCount="indefinite"/>
    </circle>
    <rect x="303" y="140" width="12" height="35" rx="6" fill="#ff007f" opacity="0.8"/>
    <circle cx="309" cy="135" r="8" fill="#00f2fe">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="2s" repeatCount="indefinite" begin="1s"/>
    </circle>
    
    <!-- Neck -->
    <rect x="225" y="285" width="50" height="25" rx="8" fill="#2a3241" stroke="#00f2fe" stroke-width="2"/>
    
    <!-- Body (tech suit) -->
    <rect x="180" y="305" width="140" height="130" rx="18" fill="#2a3241" stroke="#00f2fe" stroke-width="3"/>
    
    <!-- Circuit patterns on body -->
    <path d="M 210 330 L 230 330 L 230 350 L 250 350 L 250 365" stroke="#00f2fe" stroke-width="2.5" fill="none" opacity="0.8"/>
    <path d="M 290 330 L 270 330 L 270 350 L 250 350" stroke="#ff007f" stroke-width="2.5" fill="none" opacity="0.8"/>
    <circle cx="250" cy="350" r="4" fill="#00f2fe">
        <animate attributeName="r" values="4;6;4" dur="1.5s" repeatCount="indefinite"/>
    </circle>
    
    <!-- Chest plate -->
    <rect x="220" y="340" width="60" height="50" rx="8" fill="#1a1f35" stroke="#4361ee" stroke-width="2" opacity="0.6"/>
    <circle cx="250" cy="365" r="12" fill="none" stroke="url(#glowGrad)" stroke-width="2"/>
    <circle cx="250" cy="365" r="6" fill="#00f2fe" opacity="0.8">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="1s" repeatCount="indefinite"/>
    </circle>
    
    <!-- Arms -->
    <rect x="140" y="320" width="40" height="22" rx="11" fill="#2a3241" stroke="#ff007f" stroke-width="2.5"/>
    <rect x="320" y="320" width="40" height="22" rx="11" fill="#2a3241" stroke="#ff007f" stroke-width="2.5"/>
    
    <!-- Shoulder details -->
    <circle cx="180" cy="315" r="8" fill="#ff007f" opacity="0.6"/>
    <circle cx="320" cy="315" r="8" fill="#ff007f" opacity="0.6"/>
    
    <!-- Gloves/Hands -->
    <rect x="130" y="340" width="18" height="28" rx="9" fill="#4361ee" stroke="#00f2fe" stroke-width="1.5"/>
    <rect x="352" y="340" width="18" height="28" rx="9" fill="#4361ee" stroke="#00f2fe" stroke-width="1.5"/>
    
    <!-- Tech lines on hands -->
    <line x1="135" y1="350" x2="143" y2="350" stroke="#00f2fe" stroke-width="1"/>
    <line x1="357" y1="350" x2="365" y2="350" stroke="#00f2fe" stroke-width="1"/>
    
    <!-- Decorative glow elements -->
    <circle cx="250" cy="250" r="180" fill="none" stroke="url(#glowGrad)" stroke-width="1" opacity="0.2">
        <animate attributeName="r" values="180;190;180" dur="3s" repeatCount="indefinite"/>
    </circle>
    
    <!-- Text label -->
    <text x="250" y="470" font-family="Arial, sans-serif" font-size="28" fill="#00f2fe" text-anchor="middle" font-weight="bold" letter-spacing="2">
        LUMEN
    </text>
    <text x="250" y="490" font-family="Arial, sans-serif" font-size="14" fill="#8a9bb8" text-anchor="middle" font-weight="normal" letter-spacing="1">
        AI ASSISTANT
    </text>
</svg>'''
    
    # Try to convert to PNG using PIL if available
    try:
        from PIL import Image
        from io import BytesIO
        import cairosvg
        
        # Convert SVG to PNG
        png_data = cairosvg.svg2png(bytestring=svg_content.encode('utf-8'))
        with open(avatar_path, 'wb') as f:
            f.write(png_data)
        
        print(f"✅ PNG avatar created at: {avatar_path}")
        
    except ImportError:
        # Fallback: Save as SVG with .png extension (browsers can render it)
        svg_path = images_dir / "avatar.svg"
        with open(svg_path, 'w') as f:
            f.write(svg_content)
        
        print(f"⚠️  cairosvg not available. SVG saved at: {svg_path}")
        print(f"📝 To use it:")
        print(f"   1. Open {svg_path} in a browser")
        print(f"   2. Take a screenshot")
        print(f"   3. Save as {avatar_path}")
        print(f"\n   OR install cairosvg: pip install cairosvg")
        
        # Also create a simple emoji fallback
        print(f"\n💡 For now, the website will show an emoji placeholder")
        
    return True

if __name__ == "__main__":
    print("🤖 Creating Lumen AI Avatar Placeholder...")
    print("=" * 50)
    
    try:
        success = create_avatar_placeholder()
        if success:
            print("\n" + "=" * 50)
            print("✅ DONE! Avatar placeholder ready.")
            print("\n📍 Location: static/images/")
            print("\n🌐 Start your server and check bottom-right corner!")
            print("\n💡 TIP: Replace with your custom character image for best results")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n🔧 Manual steps:")
        print("   1. Save any image as 'avatar.png'")
        print("   2. Place in: static/images/")
        print("   3. Refresh browser")

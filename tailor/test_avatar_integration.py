"""
Avatar Integration Test Script
Verifies all avatar components are properly integrated
"""

import os
from pathlib import Path
import re

def check_file_exists(file_path, description):
    """Check if a file exists"""
    exists = os.path.exists(file_path)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {file_path}")
    return exists

def check_content_in_file(file_path, pattern, description):
    """Check if file contains specific content"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            found = re.search(pattern, content, re.IGNORECASE | re.DOTALL)
            status = "✅" if found else "❌"
            print(f"{status} {description}")
            return found is not None
    except Exception as e:
        print(f"❌ Error reading {file_path}: {e}")
        return False

def run_tests():
    """Run all integration tests"""
    
    print("🤖 LUMEN AI AVATAR INTEGRATION TEST")
    print("=" * 60)
    
    base_dir = Path(__file__).parent
    static_dir = base_dir / "static"
    
    results = {
        'passed': 0,
        'failed': 0
    }
    
    # Test 1: Check directory structure
    print("\n📁 TEST 1: Directory Structure")
    print("-" * 60)
    
    checks = [
        (static_dir, "Static directory exists"),
        (static_dir / "css", "CSS directory exists"),
        (static_dir / "js", "JS directory exists"),
        (static_dir / "images", "Images directory exists"),
    ]
    
    for path, desc in checks:
        if check_file_exists(path, desc):
            results['passed'] += 1
        else:
            results['failed'] += 1
    
    # Test 2: Check required files
    print("\n📄 TEST 2: Required Files")
    print("-" * 60)
    
    files = [
        (static_dir / "index.html", "index.html"),
        (static_dir / "css" / "style.css", "style.css"),
        (static_dir / "js" / "app.js", "app.js"),
    ]
    
    for path, desc in files:
        if check_file_exists(path, desc):
            results['passed'] += 1
        else:
            results['failed'] += 1
    
    # Test 3: Check HTML integration
    print("\n🌐 TEST 3: HTML Integration")
    print("-" * 60)
    
    html_file = static_dir / "index.html"
    if html_file.exists():
        html_checks = [
            (r'id="avatarAssistant"', "Avatar container ID present"),
            (r'class="avatar-assistant"', "Avatar assistant class present"),
            (r'class="avatar-image"', "Avatar image class present"),
            (r'id="avatarImage"', "Avatar image ID present"),
            (r'class="avatar-glow"', "Avatar glow effect present"),
            (r'class="avatar-status-indicator"', "Status indicator present"),
            (r'class="avatar-speech-bubble"', "Speech bubble present"),
            (r'id="chatInterface"', "Chat interface present"),
            (r'class="chat-interface"', "Chat interface class present"),
            (r'id="chatMessages"', "Chat messages container present"),
            (r'id="chatInput"', "Chat input field present"),
        ]
        
        for pattern, desc in html_checks:
            if check_content_in_file(html_file, pattern, desc):
                results['passed'] += 1
            else:
                results['failed'] += 1
    else:
        print("❌ HTML file not found, skipping HTML checks")
        results['failed'] += len(html_checks)
    
    # Test 4: Check CSS styling
    print("\n🎨 TEST 4: CSS Styling")
    print("-" * 60)
    
    css_file = static_dir / "css" / "style.css"
    if css_file.exists():
        css_checks = [
            (r'\.avatar-assistant', "Avatar assistant styles"),
            (r'\.avatar-container', "Avatar container styles"),
            (r'\.avatar-image', "Avatar image styles"),
            (r'\.avatar-glow', "Avatar glow styles"),
            (r'\.avatar-speech-bubble', "Speech bubble styles"),
            (r'@keyframes avatarFloat', "Float animation"),
            (r'@keyframes avatarPulse', "Pulse animation"),
            (r'\.chat-interface', "Chat interface styles"),
            (r'\.chat-message', "Chat message styles"),
            (r'\.chat-input', "Chat input styles"),
            (r'\.typing-indicator', "Typing indicator styles"),
        ]
        
        for pattern, desc in css_checks:
            if check_content_in_file(css_file, pattern, desc):
                results['passed'] += 1
            else:
                results['failed'] += 1
    else:
        print("❌ CSS file not found, skipping CSS checks")
        results['failed'] += len(css_checks)
    
    # Test 5: Check JavaScript functionality
    print("\n⚙️  TEST 5: JavaScript Functionality")
    print("-" * 60)
    
    js_file = static_dir / "js" / "app.js"
    if js_file.exists():
        js_checks = [
            (r'initAvatarAssistant', "Avatar initialization function"),
            (r'toggleChat', "Toggle chat function"),
            (r'sendChatMessage', "Send message function"),
            (r'getAIResponse', "AI response function"),
            (r'addChatMessage', "Add message function"),
            (r'showTypingIndicator', "Typing indicator function"),
            (r'updateAvatarSpeech', "Update speech function"),
            (r'avatarReactToSystem', "System reaction function"),
            (r'handleChatKeyPress', "Keyboard handler"),
        ]
        
        for pattern, desc in js_checks:
            if check_content_in_file(js_file, pattern, desc):
                results['passed'] += 1
            else:
                results['failed'] += 1
    else:
        print("❌ JS file not found, skipping JS checks")
        results['failed'] += len(js_checks)
    
    # Test 6: Check avatar image
    print("\n🖼️  TEST 6: Avatar Image")
    print("-" * 60)
    
    avatar_path = static_dir / "images" / "avatar.png"
    if check_file_exists(avatar_path, "Avatar image (avatar.png)"):
        results['passed'] += 1
        
        # Check file size
        size = os.path.getsize(avatar_path)
        if size > 100:  # At least 100 bytes
            print(f"✅ Avatar image size: {size:,} bytes")
            results['passed'] += 1
        else:
            print(f"⚠️  Avatar image might be placeholder ({size} bytes)")
            results['failed'] += 1
    else:
        print("⚠️  Avatar image not found - will use emoji fallback")
        print("💡 Run: python download_avatar_placeholder.py")
        results['failed'] += 1
    
    # Test 7: Check documentation
    print("\n📚 TEST 7: Documentation")
    print("-" * 60)
    
    docs = [
        (base_dir / "AVATAR_GUIDE.md", "Avatar Guide"),
        (base_dir / "SETUP_AVATAR_IMAGE.md", "Setup Instructions"),
        (base_dir / "AVATAR_IMPLEMENTATION_SUMMARY.md", "Implementation Summary"),
        (base_dir / "WHERE_IS_AVATAR.md", "Troubleshooting Guide"),
    ]
    
    for path, desc in docs:
        if check_file_exists(path, desc):
            results['passed'] += 1
        else:
            results['failed'] += 1
    
    # Final Report
    print("\n" + "=" * 60)
    print("📊 FINAL REPORT")
    print("=" * 60)
    
    total = results['passed'] + results['failed']
    percentage = (results['passed'] / total * 100) if total > 0 else 0
    
    print(f"\n✅ Passed: {results['passed']}/{total}")
    print(f"❌ Failed: {results['failed']}/{total}")
    print(f"📈 Success Rate: {percentage:.1f}%")
    
    if percentage >= 90:
        print("\n🎉 EXCELLENT! Avatar integration is complete!")
        print("🚀 Ready to launch! Just add your avatar image.")
    elif percentage >= 70:
        print("\n👍 GOOD! Most components are in place.")
        print("🔧 Fix the failed checks above.")
    else:
        print("\n⚠️  NEEDS WORK! Several components are missing.")
        print("📖 Review the implementation guide.")
    
    # Action items
    print("\n" + "=" * 60)
    print("📝 ACTION ITEMS")
    print("=" * 60)
    
    if not (static_dir / "images" / "avatar.png").exists():
        print("\n1️⃣  ADD AVATAR IMAGE:")
        print("   - Save your character image as 'avatar.png'")
        print("   - Place in: static/images/")
        print("   - Or run: python download_avatar_placeholder.py")
    
    print("\n2️⃣  START SERVER:")
    print("   - Run: python app.py")
    print("   - Or: python main.py")
    print("   - Navigate to: http://localhost:5000")
    
    print("\n3️⃣  TEST AVATAR:")
    print("   - Look for avatar in bottom-right corner")
    print("   - Hover to see speech bubble")
    print("   - Click to open chat interface")
    print("   - Type messages to test AI responses")
    
    print("\n4️⃣  CUSTOMIZE (Optional):")
    print("   - Edit responses in app.js")
    print("   - Modify styles in style.css")
    print("   - Add more AI capabilities")
    
    print("\n" + "=" * 60)
    print("📖 Need Help? Read: WHERE_IS_AVATAR.md")
    print("=" * 60)
    
    return results

if __name__ == "__main__":
    try:
        results = run_tests()
    except Exception as e:
        print(f"\n❌ Test Error: {e}")
        import traceback
        traceback.print_exc()

#!/usr/bin/env python3
"""
Setup script for LLM-Based Chat Content Moderation
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_ollama():
    """Check if Ollama is installed and running"""
    print("🔍 Checking Ollama installation...")
    try:
        result = subprocess.run("ollama --version", shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Ollama is installed")
            print(f"Version: {result.stdout.strip()}")
            return True
        else:
            print("❌ Ollama is not installed or not in PATH")
            return False
    except Exception as e:
        print(f"❌ Error checking Ollama: {e}")
        return False

def check_model():
    """Check if the required model is available"""
    print("🔍 Checking for Gemma model...")
    try:
        result = subprocess.run("ollama list", shell=True, capture_output=True, text=True)
        if "gemma2:9b" in result.stdout or "gemma" in result.stdout.lower():
            print("✅ Gemma model found")
            return True
        else:
            print("⚠️  Gemma model not found. You may need to install it:")
            print("   ollama pull gemma2:9b")
            return False
    except Exception as e:
        print(f"❌ Error checking models: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Setting up LLM-Based Chat Content Moderation")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Check Ollama
    if not check_ollama():
        print("\n📋 To install Ollama:")
        print("   1. Visit: https://ollama.ai/")
        print("   2. Download and install Ollama")
        print("   3. Run: ollama pull gemma2:9b")
        print("   4. Run this setup script again")
        sys.exit(1)
    
    # Check model
    check_model()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📖 Next steps:")
    print("   1. Make sure Ollama is running")
    print("   2. Run: python llm_filter.py")
    print("   3. Check the README.md for detailed usage instructions")

if __name__ == "__main__":
    main()

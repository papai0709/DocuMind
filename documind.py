#!/usr/bin/env python3
"""
DocuMind - Main Launcher
This is the primary entry point for DocuMind.
It delegates to the appropriate launcher in the launchers/ directory.
"""

import os
import sys
import subprocess
import platform

def main():
    """Main launcher that delegates to the appropriate platform launcher."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    launchers_dir = os.path.join(current_dir, "launchers")
    
    # Check if launchers directory exists
    if not os.path.exists(launchers_dir):
        print("❌ Error: Launchers directory not found!")
        print("Please ensure you have the complete DocuMind installation.")
        sys.exit(1)
    
    # Import the universal launcher
    sys.path.insert(0, launchers_dir)
    
    try:
        from launch import DocuMindLauncher
        launcher = DocuMindLauncher()
        success = launcher.run()
        sys.exit(0 if success else 1)
    except ImportError as e:
        print(f"❌ Error importing launcher: {e}")
        print("Falling back to direct launcher execution...")
        
        # Fallback: execute the launcher directly
        launch_script = os.path.join(launchers_dir, "launch.py")
        if os.path.exists(launch_script):
            subprocess.run([sys.executable, launch_script] + sys.argv[1:])
        else:
            print("❌ Could not find launch.py in launchers directory!")
            sys.exit(1)

if __name__ == "__main__":
    main()
import subprocess
import time
import os
from concurrent.futures import ThreadPoolExecutor

class ChromeProfileLauncher:
    def __init__(self):
        # Common Chrome installation paths on Windows
        self.chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Users\{}\AppData\Local\Google\Chrome\Application\chrome.exe".format(os.getenv('USERNAME'))
        ]
        self.chrome_path = self.find_chrome_executable()
        
    def find_chrome_executable(self):
        """Find Chrome executable on the system"""
        for path in self.chrome_paths:
            if os.path.exists(path):
                return path
        raise FileNotFoundError("Chrome executable not found. Please install Chrome or update the path.")
    
    def launch_chrome_profile(self, profile_name, url="https://x.com"):
        """Launch a single Chrome profile"""
        try:
            # Create profile directory path
            profile_dir = os.path.join(os.getenv('USERPROFILE'), 'ChromeProfiles', profile_name)
            
            # Chrome arguments
            args = [
                self.chrome_path,
                f"--user-data-dir={profile_dir}",
                f"--profile-directory=Default",
                url,
                "--new-window",
                "--disable-web-security",  # Optional: if you need to bypass some restrictions
                "--disable-features=VizDisplayCompositor"  # Optional: for stability
            ]
            
            # Launch Chrome
            process = subprocess.Popen(args, 
                                     stdout=subprocess.DEVNULL, 
                                     stderr=subprocess.DEVNULL)
            
            print(f"✅ Launched Chrome profile: {profile_name}")
            return process
            
        except Exception as e:
            print(f"❌ Failed to launch profile {profile_name}: {str(e)}")
            return None
    
    def launch_all_profiles(self, profile_names, url="https://x.com", max_workers=10):
        """Launch all Chrome profiles simultaneously"""
        print(f"🚀 Launching {len(profile_names)} Chrome profiles...")
        print(f"📍 Target URL: {url}")
        print("-" * 50)
        
        # Use ThreadPoolExecutor to launch profiles in parallel
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [
                executor.submit(self.launch_chrome_profile, profile_name, url) 
                for profile_name in profile_names
            ]
            
            # Wait for all launches to complete
            processes = []
            for future in futures:
                process = future.result()
                if process:
                    processes.append(process)
        
        print("-" * 50)
        print(f"✨ Successfully launched {len(processes)} Chrome instances!")
        return processes

def main():
    # Configure your profile names here
    profile_names = [
        "TwitterAccount1",
        "TwitterAccount2", 
        "TwitterAccount3",
        "TwitterAccount4",
        "TwitterAccount5",
        "TwitterAccount6",
        "TwitterAccount7",
        "TwitterAccount8",
        "TwitterAccount9",
        "TwitterAccount10"
    ]
    
    # You can also customize the URL if needed
    target_url = "https://x.com"
    
    try:
        launcher = ChromeProfileLauncher()
        processes = launcher.launch_all_profiles(profile_names, target_url)
        
        print("\n🎉 All profiles launched successfully!")
        print("💡 Tip: Each profile will have its own separate user data directory")
        print("📝 Note: You may need to log in to each account on first use")
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main() 
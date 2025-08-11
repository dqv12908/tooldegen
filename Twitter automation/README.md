# Twitter Chrome Profile Automation

This project helps you automatically launch multiple Chrome profiles simultaneously to manage your Twitter accounts more efficiently.

## 🚀 Quick Start

You have 3 options to launch your 10 Twitter accounts:

### Option 1: Python Script (Recommended)
```bash
python chrome_profile_launcher.py
```

### Option 2: Batch File (Simple)
Double-click `launch_profiles.bat` or run:
```cmd
launch_profiles.bat
```

### Option 3: PowerShell (Advanced)
```powershell
.\launch_profiles.ps1
```

## ✨ Features

- **🚀 Simultaneous Launch**: All 10 profiles open at once
- **🔒 Isolated Profiles**: Each account has separate browser data
- **⚡ Fast Execution**: Parallel processing for quick startup
- **🎯 Direct Navigation**: Goes straight to x.com
- **🛠️ Customizable**: Easy to modify profile names and URLs

## 📋 First-Time Setup

1. **Run any script** - Chrome profiles will be created automatically
2. **Log into each account** - You'll need to do this once per profile
3. **Save credentials** - Let Chrome remember your login info
4. **You're done!** - Future runs will be fully automated

## 📁 Profile Storage

Profiles are stored in: `%USERPROFILE%\ChromeProfiles\`
- TwitterAccount1
- TwitterAccount2
- ... (up to TwitterAccount10)

## ⚙️ Customization

### Change Profile Names
Edit the `profile_names` list in `chrome_profile_launcher.py`:
```python
profile_names = [
    "MyAccount1",
    "MyAccount2",
    # ... add your custom names
]
```

### Change Target URL
Modify the `target_url` variable to go to specific tweets:
```python
target_url = "https://x.com/yourusername/status/1234567890"
```

## 💡 Pro Tips

- Each profile maintains separate cookies, bookmarks, and settings
- You can have different extensions installed per profile
- Use the Python script for the most reliable experience
- The batch file is fastest for simple usage
- PowerShell script offers the most advanced features

## 🔧 Troubleshooting

**Chrome not found?**
- Update the Chrome path in the scripts
- Most common locations are already included

**Profiles not loading?**
- Make sure you have write permissions to your user folder
- Try running as administrator

**Need different Chrome versions?**
- Update the `chrome_paths` list in the Python script

## 🎯 Use Cases

Perfect for:
- Managing multiple Twitter accounts
- Social media marketing campaigns
- Community management
- Brand account coordination
- Testing across different profiles

Now you can comment on your main account's posts from all 10 accounts with just one click! 🎉 
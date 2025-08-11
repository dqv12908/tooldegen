@echo off
echo Launching 10 Chrome profiles for Twitter automation...

set CHROME_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"
set URL=https://x.com

REM Launch 10 different Chrome profiles
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount1" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount2" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount3" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount4" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount5" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount6" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount7" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount8" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount9" %URL%
start "" %CHROME_PATH% --user-data-dir="%USERPROFILE%\ChromeProfiles\TwitterAccount10" %URL%

echo All profiles launched!
pause 
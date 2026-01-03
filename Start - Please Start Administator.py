import subprocess
import tempfile
import os
import time

# ===============================
# EMBEDDED POWERSHELL GUI (.ps1)
# ===============================
PS1_CONTENT = r'''
Add-Type -AssemblyName PresentationFramework

$window = New-Object Windows.Window
$window.Title = "Pasha Network"
$window.Width = 460
$window.Height = 150
$window.WindowStyle = "None"
$window.ResizeMode = "NoResize"
$window.Topmost = $true
$window.ShowInTaskbar = $false
$window.WindowStartupLocation = "CenterScreen"

$text = New-Object Windows.Controls.TextBlock
$text.Text = "Pasha Network wishing you good use"
$text.FontSize = 22
$text.HorizontalAlignment = "Center"
$text.VerticalAlignment = "Center"

$window.Content = $text

$timer = New-Object Windows.Threading.DispatcherTimer
$timer.Interval = [TimeSpan]::FromSeconds(5)
$timer.Add_Tick({
    $timer.Stop()
    $window.Close()
})

$timer.Start()
$window.ShowDialog() | Out-Null
'''

# ===============================
# EMBEDDED REGISTRY PAYLOAD (.reg)
# ===============================
REG_CONTENT = r'''
Windows Registry Editor Version 5.00

[-HKEY_CURRENT_USER\Software\Classes\CLSID\{7B8E9164-324D-4A2E-A46D-0165FB2000EC}]
[-HKEY_CURRENT_USER\Software\Classes\Wow6432Node\CLSID\{7B8E9164-324D-4A2E-A46D-0165FB2000EC}]
[-HKEY_LOCAL_MACHINE\Software\Classes\CLSID\{7B8E9164-324D-4A2E-A46D-0165FB2000EC}]
[-HKEY_LOCAL_MACHINE\Software\Classes\Wow6432Node\CLSID\{7B8E9164-324D-4A2E-A46D-0165FB2000EC}]

[-HKEY_CURRENT_USER\Software\Classes\CLSID\{6DDF00DB-1234-46EC-8356-27E7B2051192}]
[-HKEY_CURRENT_USER\Software\Classes\Wow6432Node\CLSID\{6DDF00DB-1234-46EC-8356-27E7B2051192}]
[-HKEY_LOCAL_MACHINE\Software\Classes\CLSID\{6DDF00DB-1234-46EC-8356-27E7B2051192}]
[-HKEY_LOCAL_MACHINE\Software\Classes\Wow6432Node\CLSID\{6DDF00DB-1234-46EC-8356-27E7B2051192}]

[-HKEY_CURRENT_USER\Software\Classes\CLSID\{D5B91409-A8CA-4973-9A0B-59F713D25671}]
[-HKEY_CURRENT_USER\Software\Classes\Wow6432Node\CLSID\{D5B91409-A8CA-4973-9A0B-59F713D25671}]
[-HKEY_LOCAL_MACHINE\Software\Classes\CLSID\{D5B91409-A8CA-4973-9A0B-59F713D25671}]
[-HKEY_LOCAL_MACHINE\Software\Classes\Wow6432Node\CLSID\{D5B91409-A8CA-4973-9A0B-59F713D25671}]

[HKEY_CURRENT_USER\Software\DownloadManager]
"FName"=-
"LName"=-
"Email"=-
"Serial"=-
'''

# ===============================
# RUNTIME
# ===============================
def main():
    with tempfile.TemporaryDirectory() as tmp:
        ps1_path = os.path.join(tmp, "gui.ps1")
        reg_path = os.path.join(tmp, "payload.reg")

        with open(ps1_path, "w", encoding="utf-8") as f:
            f.write(PS1_CONTENT)

        with open(reg_path, "w", encoding="utf-8") as f:
            f.write(REG_CONTENT)

        # GUI başlat
        subprocess.Popen(
            [
                "powershell",
                "-ExecutionPolicy", "Bypass",
                "-WindowStyle", "Hidden",
                "-File", ps1_path
            ],
            shell=False
        )

        # Registry uygula
        subprocess.run(
            ["regedit", "/s", reg_path],
            shell=False,
            check=False
        )

        # GUI'nin süresi kadar bekle (opsiyonel ama temiz)
        time.sleep(5)

if __name__ == "__main__":
    main()

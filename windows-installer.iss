#define MyAppName "DataSieve"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "kaskej"
#define MyAppExeName "DataSieve.exe"

[Setup]
AppId={{B7D92B84-8A6E-4D58-93C1-3A6E55B6C201}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\Programs\DataSieve
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
OutputDir=installer
OutputBaseFilename=DataSieve_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#MyAppExeName}

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "dist\DataSieve\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\DataSieve"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\DataSieve"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch DataSieve"; Flags: nowait postinstall skipifsilent

[Setup]
; INFORMAÇÕES BÁSICAS DO PROGRAMA
AppName=Forza Automator
AppVersion=1.0
AppPublisher=Seu Nome
DefaultDirName={autopf}\Forza Automator
DisableProgramGroupPage=yes

; NOME E LOCAL DO INSTALADOR GERADO
OutputDir=.\Inno_Build
OutputBaseFilename=ForzaAutomator_Setup
Compression=lzma2/ultra64
SolidCompression=yes
SetupIconFile=compiler:SetupClassicIcon.ico
UninstallDisplayIcon={app}\ForzaAutomator.exe

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; INCLUI A PASTA GERADA PELO NUITKA E TODOS OS SEUS ARQUIVOS/SUBPASTAS
Source: "nuitka_build\forza_macro.dist\ForzaAutomator.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "nuitka_build\forza_macro.dist\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
; CRIA OS ATALHOS NO MENU INICIAR E NA ÁREA DE TRABALHO
Name: "{autoprograms}\Forza Automator"; Filename: "{app}\ForzaAutomator.exe"
Name: "{autodesktop}\Forza Automator"; Filename: "{app}\ForzaAutomator.exe"; Tasks: desktopicon

[Run]
; OPÇÃO DE ABRIR O PROGRAMA ASSIM QUE A INSTALAÇÃO TERMINAR
Filename: "{app}\ForzaAutomator.exe"; Description: "{cm:LaunchProgram,Forza Automator}"; Flags: nowait postinstall skipifsilent

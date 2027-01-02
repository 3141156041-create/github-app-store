; GitHub Software Store - Windows installer (NSIS / MUI2)
; Build in CI after PyInstaller creates dist/github-app-store.exe:
;   makensis /DAPP_VERSION=0.10.11 /DAPP_EXE=<abs exe> \
;            /DAPP_ICON=<abs icon.ico> /DLICENSE_FILE=<abs LICENSE> \
;            /DOUTPUT_FILE=<abs setup.exe> installer/github-app-store.nsi
;
; Per-user install: no administrator rights, no UAC prompt. The store is
; installed under %LOCALAPPDATA%\Programs, gets desktop + Start-menu
; shortcuts and a normal uninstall entry in Windows Settings.

Unicode True

!ifndef APP_VERSION
  !define APP_VERSION "0.10.11"
!endif
!ifndef APP_EXE
  !define APP_EXE "..\dist\github-app-store.exe"
!endif
!ifndef APP_ICON
  !define APP_ICON "..\assets\icon.ico"
!endif
!ifndef LICENSE_FILE
  !define LICENSE_FILE "..\LICENSE"
!endif
!ifndef OUTPUT_FILE
  !define OUTPUT_FILE "..\release\github-app-store-windows-setup.exe"
!endif
!ifndef WELCOME_BITMAP
  !define WELCOME_BITMAP "welcome.bmp"
!endif
!ifndef HEADER_BITMAP
  !define HEADER_BITMAP "header.bmp"
!endif

!define APP_NAME "GitHub 软件商店"
!define APP_NAME_EN "GitHub Software Store"
!define APP_PUBLISHER "离雨 / Muse"
!define APP_EXE_NAME "github-app-store.exe"
!define APP_REG_KEY "Software\GitHubSoftwareStore"
!define APP_UNINSTALL_KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\GitHubSoftwareStore"

!include "MUI2.nsh"
!include "LogicLib.nsh"

Name "${APP_NAME}"
OutFile "${OUTPUT_FILE}"
InstallDir "$LOCALAPPDATA\Programs\GitHubSoftwareStore"
InstallDirRegKey HKCU "${APP_REG_KEY}" "InstallDir"
RequestExecutionLevel user
SetCompressor /SOLID lzma
ShowInstDetails show
ShowUnInstDetails show
BrandingText "${APP_NAME} ${APP_VERSION}"

VIProductVersion "${APP_VERSION}.0"
VIAddVersionKey "ProductName" "${APP_NAME_EN}"
VIAddVersionKey "CompanyName" "${APP_PUBLISHER}"
VIAddVersionKey "FileDescription" "${APP_NAME_EN} Setup"
VIAddVersionKey "FileVersion" "${APP_VERSION}"
VIAddVersionKey "ProductVersion" "${APP_VERSION}"
VIAddVersionKey "LegalCopyright" "Copyright (c) 2026 ${APP_PUBLISHER}"

!define MUI_ICON "${APP_ICON}"
!define MUI_UNICON "${APP_ICON}"
!define MUI_WELCOMEFINISHPAGE_BITMAP "${WELCOME_BITMAP}"
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "${WELCOME_BITMAP}"
!define MUI_HEADERIMAGE
!define MUI_HEADERIMAGE_BITMAP "${HEADER_BITMAP}"
!define MUI_ABORTWARNING

!define MUI_WELCOMEPAGE_TEXT "$(WelcomeText)"

!define MUI_FINISHPAGE_TEXT "$(FinishText)"
!define MUI_FINISHPAGE_RUN "$INSTDIR\${APP_EXE_NAME}"
!define MUI_FINISHPAGE_RUN_TEXT "$(RunText)"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_UNPAGE_FINISH

!insertmacro MUI_LANGUAGE "SimpChinese"
!insertmacro MUI_LANGUAGE "English"

LangString WelcomeText ${LANG_SIMPCHINESE} "这将把 ${APP_NAME} 安装到你的电脑上。$\r$\n$\r$\n安装后会创建桌面和开始菜单快捷方式，并可在 Windows「设置 → 应用」中卸载。无需管理员权限。$\r$\n$\r$\n点击「下一步」继续。"
LangString WelcomeText ${LANG_ENGLISH} "This will install ${APP_NAME_EN} on your computer.$\r$\n$\r$\nDesktop and Start-menu shortcuts will be created, and the app can be uninstalled from Windows Settings. No administrator rights are required.$\r$\n$\r$\nClick Next to continue."
LangString FinishText ${LANG_SIMPCHINESE} "${APP_NAME} 已安装完成。以后从桌面或开始菜单打开即可，不需要再运行这个安装包。"
LangString FinishText ${LANG_ENGLISH} "${APP_NAME_EN} has been installed. Open it from the desktop or Start menu; you do not need to run this installer again."
LangString RunText ${LANG_SIMPCHINESE} "立即打开 ${APP_NAME}"
LangString RunText ${LANG_ENGLISH} "Open ${APP_NAME_EN} now"

Function .onInit
  ; Chinese first; let the user switch to English if they want.
  !insertmacro MUI_LANGDLL_DISPLAY
FunctionEnd

Section "Install"
  SetShellVarContext current
  SetOutPath "$INSTDIR"

  ; Upgrading while the store is open: Windows lets a running exe be
  ; renamed, so move the old copy aside instead of failing the install.
  IfFileExists "$INSTDIR\${APP_EXE_NAME}" 0 +3
    Delete "$INSTDIR\${APP_EXE_NAME}.old"
    Rename "$INSTDIR\${APP_EXE_NAME}" "$INSTDIR\${APP_EXE_NAME}.old"

  File "/oname=${APP_EXE_NAME}" "${APP_EXE}"
  File "/oname=LICENSE.txt" "${LICENSE_FILE}"
  Delete "$INSTDIR\${APP_EXE_NAME}.old"

  ; Clean up shortcuts from builds whose script was read as ANSI
  ; (UTF-8 without BOM), which garbled the Chinese shortcut name.
  Delete "$DESKTOP\GitHub è½¯ä»¶å•†åº—.lnk"
  Delete "$SMPROGRAMS\GitHub è½¯ä»¶å•†åº—\GitHub è½¯ä»¶å•†åº—.lnk"
  RMDir "$SMPROGRAMS\GitHub è½¯ä»¶å•†åº—"
  CreateDirectory "$SMPROGRAMS\${APP_NAME}"
  CreateShortcut "$DESKTOP\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE_NAME}" "" "$INSTDIR\${APP_EXE_NAME}" 0
  CreateShortcut "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE_NAME}" "" "$INSTDIR\${APP_EXE_NAME}" 0
  CreateShortcut "$SMPROGRAMS\${APP_NAME}\卸载 ${APP_NAME}.lnk" "$INSTDIR\Uninstall.exe" "" "$INSTDIR\Uninstall.exe" 0

  WriteUninstaller "$INSTDIR\Uninstall.exe"

  WriteRegStr HKCU "${APP_REG_KEY}" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "${APP_REG_KEY}" "Version" "${APP_VERSION}"

  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "DisplayName" "${APP_NAME}"
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "DisplayVersion" "${APP_VERSION}"
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "Publisher" "${APP_PUBLISHER}"
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "DisplayIcon" "$INSTDIR\${APP_EXE_NAME}"
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegStr HKCU "${APP_UNINSTALL_KEY}" "QuietUninstallString" '"$INSTDIR\Uninstall.exe" /S'
  WriteRegDWORD HKCU "${APP_UNINSTALL_KEY}" "NoModify" 1
  WriteRegDWORD HKCU "${APP_UNINSTALL_KEY}" "NoRepair" 1
  ; Approximate installed size in KB for Windows Settings.
  WriteRegDWORD HKCU "${APP_UNINSTALL_KEY}" "EstimatedSize" 13000
SectionEnd

Section "Uninstall"
  SetShellVarContext current

  Delete "$DESKTOP\${APP_NAME}.lnk"
  Delete "$DESKTOP\GitHub è½¯ä»¶å•†åº—.lnk"
  Delete "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk"
  Delete "$SMPROGRAMS\${APP_NAME}\卸载 ${APP_NAME}.lnk"
  RMDir "$SMPROGRAMS\${APP_NAME}"

  Delete "$INSTDIR\${APP_EXE_NAME}"
  Delete "$INSTDIR\${APP_EXE_NAME}.old"
  Delete "$INSTDIR\LICENSE.txt"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"

  DeleteRegKey HKCU "${APP_UNINSTALL_KEY}"
  DeleteRegKey HKCU "${APP_REG_KEY}"
SectionEnd

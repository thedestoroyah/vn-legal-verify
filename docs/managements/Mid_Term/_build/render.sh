#!/bin/bash
# render.sh in.(docx|pptx|xlsx) out.pdf
in=$(realpath "$1"); out=$(realpath -m "$2"); p=$(mktemp --suffix=.xml)
cat > $p <<X
<?xml version="1.0" encoding="utf-8"?>
<TaskQueueDataConvert><m_sFileFrom>$in</m_sFileFrom><m_sFileTo>$out</m_sFileTo><m_nFormatTo>513</m_nFormatTo><m_sFontDir>/home/thedestoroyah/.local/share/onlyoffice/desktopeditors/data/fonts</m_sFontDir><m_sAllFontsPath>/home/thedestoroyah/.local/share/onlyoffice/desktopeditors/data/fonts/AllFonts.js</m_sAllFontsPath><m_sThemeDir>/opt/onlyoffice/desktopeditors/converter/empty</m_sThemeDir><m_bIsNoBase64>false</m_bIsNoBase64></TaskQueueDataConvert>
X
cd /opt/onlyoffice/desktopeditors/converter && timeout 300 ./x2t $p >/dev/null 2>&1; rc=$?; rm -f $p; exit $rc

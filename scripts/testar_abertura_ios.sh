#!/bin/bash
# Compila para o iPhone virtual, abre o app e confere se ele continua aberto.
# Uso: testar_abertura_ios.sh <pasta do projeto> <nome do teste> <id do simulador>
# Termina com erro se o app fechar. Saída: teste-ios/<nome>.png, .log e .ips (relatório de falha)
PROJ="$1"; NOME="$2"; UDID="$3"; ID=com.solano.multiplicamente
OUT="$PWD/teste-ios"; mkdir -p "$OUT"
( cd "$PROJ" && npm ci --legacy-peer-deps --silent && npx cap sync ios ) || exit 2
xcodebuild -project "$PROJ/ios/App/App.xcodeproj" -scheme App -configuration Release \
  -destination "id=$UDID" -derivedDataPath "/tmp/dd-$NOME" CODE_SIGNING_ALLOWED=NO build > "$OUT/$NOME-build.log" 2>&1 \
  || { grep -E "error:|FAILED" "$OUT/$NOME-build.log" | head -20; exit 2; }
APP="/tmp/dd-$NOME/Build/Products/Release-iphonesimulator/App.app"
/usr/libexec/PlistBuddy -c "Print :DTSDKName" -c "Print :CFBundleShortVersionString" "$APP/Info.plist"
xcrun simctl uninstall "$UDID" $ID 2>/dev/null
xcrun simctl install "$UDID" "$APP" || exit 2
touch /tmp/antes-$NOME
xcrun simctl launch "$UDID" $ID
# Vigia por 25 s (passa do limite de 20 s do appReadyTimeout); para antes se o app fechar
for _ in $(seq 25); do
  xcrun simctl spawn "$UDID" launchctl list | grep -q "$ID" || break
  sleep 1
done
xcrun simctl io "$UDID" screenshot "$OUT/$NOME.png"
xcrun simctl spawn "$UDID" log show --last 1m --style compact --predicate 'process == "App"' > "$OUT/$NOME.log" 2>&1
find ~/Library/Logs/DiagnosticReports -name "App*.ips" -newer /tmp/antes-$NOME -exec cp {} "$OUT/$NOME.ips" \;
if ! xcrun simctl spawn "$UDID" launchctl list | grep -q "$ID"; then
  grep -hoE '"[^"]*UIScene[^"]*"' "$OUT/$NOME.ips" 2>/dev/null | head -3
  echo "RESULTADO $NOME: FECHOU SOZINHO (não abre)"; exit 1
fi
# Aberto, mas com a tela em branco, também reprova
swift "$(dirname "$0")/ler_tela.swift" "$OUT/$NOME.png" > "$OUT/$NOME-tela.txt" || { echo "Não consegui ler a tela"; exit 3; }
echo "TELA: $(tr '\n' '/' < "$OUT/$NOME-tela.txt")"
if [ "$(grep -cE '[[:alpha:]]{3,}' "$OUT/$NOME-tela.txt")" -lt 2 ]; then echo "RESULTADO $NOME: ABRIU COM A TELA EM BRANCO"; exit 1; fi
echo "RESULTADO $NOME: ABRIU, com conteúdo na tela"

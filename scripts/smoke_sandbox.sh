#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$1"
test ! -e "$WORK" || { echo 'Refusing nonempty/existing work directory'; exit 1; }
mkdir -p "$WORK"
VERSION="$(python3 -c 'import tomllib,sys; print(tomllib.load(open(sys.argv[1],"rb"))["versions"]["neoforge"])' "$ROOT/pack.toml")"
python3 "$ROOT/scripts/validate_repo.py"
python3 "$ROOT/scripts/download_pinned_mods.py" --target "$WORK/mods"
unset CF_API_KEY # Never expose provider credential to the modded JVM.
cd "$WORK"
URL="https://maven.neoforged.net/releases/net/neoforged/neoforge/$VERSION/neoforge-$VERSION-installer.jar"
curl -fL --retry 2 -o installer.jar "$URL"
curl -fL --retry 2 -o installer.sha1 "$URL.sha1"
python3 -c 'import hashlib,pathlib; p=pathlib.Path; assert hashlib.sha1(p("installer.jar").read_bytes()).hexdigest()==p("installer.sha1").read_text().split()[0].lower()'
java -jar installer.jar --installServer
printf 'eula=true\n' > eula.txt
printf 'level-type=minecraft:normal\nlevel-name=world\nserver-ip=127.0.0.1\nview-distance=4\nsimulation-distance=4\n' > server.properties
for path in config defaultconfigs kubejs; do
  if [[ -d "$ROOT/$path" ]]; then cp -a "$ROOT/$path" "$WORK/$path"; fi
done
mkfifo cmd.fifo
(
  for ((i=0;i<600;i++)); do
    if grep -Eq 'Done \([0-9.,]+s\)!' server.log 2>/dev/null; then
      sleep 3
      printf 'stop\n'
      exit 0
    fi
    sleep 1
  done
  printf 'stop\n'
) > cmd.fifo &
STOPPER=$!
trap 'kill "$STOPPER" 2>/dev/null || true' EXIT
timeout 660 bash ./run.sh nogui < cmd.fifo > server.log 2>&1
grep -Eq 'Done \([0-9.,]+s\)!' server.log
grep -Fq 'Saving worlds' server.log
echo 'SERVER PASS: disposable ordinary Overworld dedicated-server startup/shutdown only'

#!/bin/sh
# macscope installer — https://github.com/rbalage/macscope-blood
# Builds the Blood port and puts `macscope` on your PATH.
set -eu

REPO="rbalage/macscope-blood"
DIR="${MACSCOPE_DIR:-$HOME/.macscope}"
BIN_DIR="${MACSCOPE_BIN_DIR:-$HOME/.local/bin}"

command -v git >/dev/null 2>&1 || { echo "macscope: git is required" >&2; exit 1; }
command -v curl >/dev/null 2>&1 || { echo "macscope: curl is required" >&2; exit 1; }

# 1. Blood toolchain (blood-lang.org/install.sh puts it in ~/.blood/bin).
BLOOD=""
if command -v blood >/dev/null 2>&1 && blood --version 2>/dev/null | grep -q '^blood '; then
  BLOOD="$(command -v blood)"
elif [ -x "$HOME/.blood/bin/blood" ]; then
  BLOOD="$HOME/.blood/bin/blood"
else
  echo "macscope: installing the Blood toolchain..."
  curl -fsSL https://blood-lang.org/install.sh | sh
  BLOOD="$HOME/.blood/bin/blood"
fi
[ -x "$BLOOD" ] || { echo "macscope: Blood toolchain not found" >&2; exit 1; }

# 2. Source.
if [ -d "$DIR/.git" ]; then
  echo "macscope: updating $DIR"
  git -C "$DIR" pull --ff-only --quiet
else
  echo "macscope: cloning $DIR"
  git clone --depth 1 --quiet "https://github.com/$REPO.git" "$DIR"
fi

# 3. Build.
echo "macscope: building with $BLOOD"
( cd "$DIR" && "$BLOOD" build --release -o macscope )

# 4. Install.
mkdir -p "$BIN_DIR"
cp "$DIR/macscope" "$BIN_DIR/macscope"
chmod +x "$BIN_DIR/macscope"
echo "macscope: installed $BIN_DIR/macscope"

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) echo "macscope: add $BIN_DIR to your PATH ->  export PATH=\"$BIN_DIR:\$PATH\"" ;;
esac

# 5. Make sure `macscope` on PATH is the Blood build we just installed.
RESOLVED="$(command -v macscope 2>/dev/null || true)"
if [ -n "$RESOLVED" ] && [ "$RESOLVED" != "$BIN_DIR/macscope" ]; then
  echo ""
  echo "macscope: WARNING — '$RESOLVED' comes first on your PATH and is a different build."
  case "$RESOLVED" in
    /opt/homebrew/*|/usr/local/bin/*|/usr/local/Cellar/*|/opt/homebrew/Cellar/*)
      if command -v brew >/dev/null 2>&1; then
        echo "macscope: that is the old Homebrew (Rust) version. Remove it with:"
        echo "            brew uninstall macscope"
      fi
      ;;
  esac
  echo "macscope: or put $BIN_DIR first:  export PATH=\"$BIN_DIR:\$PATH\""
  echo "macscope: installed build is $("$BIN_DIR/macscope" --version) ($BIN_DIR/macscope)"
else
  echo "macscope: ready -> $("$BIN_DIR/macscope" --version) at $BIN_DIR/macscope"
fi

"$BIN_DIR/macscope" --version

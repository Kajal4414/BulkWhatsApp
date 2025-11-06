#!/bin/bash
# WhatsApp Bulk Sender - Simple Launcher

VENV="$HOME/.whatsapp_venv"

# Setup if needed
if [ ! -d "$VENV" ]; then
    echo "First time setup..."
    python3 -m venv "$VENV"
    "$VENV/bin/pip3" install -q pywhatkit pillow
    "$VENV/bin/pip3" uninstall -y mouseinfo 2>/dev/null
fi

# Run
"$VENV/bin/python3" "$(dirname "$0")/send.py"

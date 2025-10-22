#!/bin/bash
# CTF Challenge Manager Script - Dynamic Edition

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Get the script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Discover challenges dynamically
discover_challenges() {
    local challenges=()
    
    # Search in ali/ and web/ directories
    for category_dir in "$SCRIPT_DIR"/ali "$SCRIPT_DIR"/web; do
        if [ -d "$category_dir" ]; then
            category=$(basename "$category_dir")
            for challenge_dir in "$category_dir"/*; do
                if [ -d "$challenge_dir" ] && [ -f "$challenge_dir/app.py" ]; then
                    challenge=$(basename "$challenge_dir")
                    # Extract port from app.py
                    port=$(grep -oP 'app\.run\([^)]*port\s*=\s*\K\d+' "$challenge_dir/app.py" 2>/dev/null || echo "")
                    if [ -n "$port" ]; then
                        challenges+=("$category|$challenge|$port")
                    fi
                fi
            done
        fi
    done
    
    # Sort by port
    printf '%s\n' "${challenges[@]}" | sort -t'|' -k3 -n
}

get_challenge_count() {
    discover_challenges | wc -l
}


show_urls() {
    echo -e "${GREEN}═══ Challenge URLs ═══${NC}"
    echo ""
    
    local current_category=""
    while IFS='|' read -r category challenge port; do
        if [ "$category" != "$current_category" ]; then
            [ -n "$current_category" ] && echo ""
            current_category="$category"
            echo -e "${YELLOW}${category^^} CATEGORY:${NC}"
        fi
        # Format challenge name nicely
        local formatted_name=$(echo "$challenge" | tr '_' ' ' | sed 's/\b\(.\)/\u\1/g')
        printf "  • %-30s → http://localhost:${port}\n" "$formatted_name"
    done < <(discover_challenges)
    echo ""
}

start_all() {
    echo -e "${GREEN}Starting all CTF challenges...${NC}"
    docker compose up -d --build
    echo -e "${GREEN}✓ All challenges started!${NC}"
    echo ""
    show_urls
}

stop_all() {
    echo -e "${YELLOW}Stopping all CTF challenges...${NC}"
    docker compose down
    echo -e "${GREEN}✓ All challenges stopped!${NC}"
}

show_help() {
    local count=$(get_challenge_count)
    echo "Usage: ./ctf-manager.sh [command]"
    echo ""
    echo "Commands:"
    echo "  start       - Start all CTF challenges"
    echo "  stop        - Stop all CTF challenges"
    echo "  urls        - Display challenge URLs"
    echo ""
    echo "Currently managing: $count challenge(s)"
    echo ""
}

case "${1:-help}" in
    start)
        start_all
        ;;
    stop)
        stop_all
        ;;
    restart)
        restart_all
        ;;
    urls)
        show_urls
        ;;
    clean)
        clean_all
        ;;
esac

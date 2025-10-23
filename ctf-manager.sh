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
    
    # Parse docker-compose.yml for container names and ports
    local container_name=""
    while IFS= read -r line; do
        if [[ $line =~ ^[[:space:]]*container_name:[[:space:]]*(.+)$ ]]; then
            container_name="${BASH_REMATCH[1]}"
        elif [[ $line =~ ^[[:space:]]*-[[:space:]]\"([0-9]+): ]]; then
            port="${BASH_REMATCH[1]}"
            if [ -n "$container_name" ] && [ -n "$port" ]; then
                challenges+=("$container_name|$port")
                container_name=""
            fi
        fi
    done < "$SCRIPT_DIR/docker-compose.yml"
    
    # Sort by port
    printf '%s\n' "${challenges[@]}" | sort -t'|' -k2 -n
}

get_challenge_count() {
    discover_challenges | wc -l
}


show_urls() {
    # Get the device's IP address
    local device_ip
    device_ip=$(ipconfig getifaddr en0 2>/dev/null || echo "localhost") # For macOS, use en0 for Wi-Fi

    echo -e "${GREEN}All challenges are up:${NC}"
    echo ""

    local counter=0
    while IFS='|' read -r container_name port; do
        # Format the container name (replace underscores with spaces and capitalize words)
        local formatted_name=$(echo "$container_name" | tr '_' ' ' | sed 's/\b\(.\)/\u\1/g')
        # Print the formatted output
        printf "  Weasel %02d: http://%s:%s (%s)\n" "$counter" "$device_ip" "$port" "$formatted_name"
        counter=$((counter + 1))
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

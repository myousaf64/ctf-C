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

show_status() {
    echo -e "${BLUE}═══ Challenge Status ═══${NC}"
    docker compose ps
    echo ""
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

restart_all() {
    echo -e "${YELLOW}Restarting all CTF challenges...${NC}"
    docker compose restart
    echo -e "${GREEN}✓ All challenges restarted!${NC}"
}

show_logs() {
    if [ -z "$1" ]; then
        echo -e "${BLUE}Showing logs for all challenges (Ctrl+C to exit)...${NC}"
        docker compose logs -f
    else
        echo -e "${BLUE}Showing logs for $1 (Ctrl+C to exit)...${NC}"
        docker compose logs -f "$1"
    fi
}

test_connectivity() {
    echo -e "${BLUE}Testing challenge connectivity...${NC}"
    echo ""
    
    while IFS='|' read -r category challenge port; do
        local formatted_name=$(echo "$challenge" | tr '_' ' ' | sed 's/\b\(.\)/\u\1/g')
        status=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:$port 2>/dev/null)
        
        # Success: 200 (OK), 302 (Redirect), 301 (Moved)
        if [[ "$status" =~ ^(200|301|302)$ ]]; then
            printf "  ${GREEN}✓${NC} Port %-5s (%-30s): ${GREEN}OK${NC} (HTTP $status)\n" "$port" "$formatted_name"
        else
            printf "  ${RED}✗${NC} Port %-5s (%-30s): ${RED}FAILED${NC} (HTTP $status)\n" "$port" "$formatted_name"
        fi
    done < <(discover_challenges)
    echo ""
}

show_help() {
    local count=$(get_challenge_count)
    echo "Usage: ./ctf-manager.sh [command]"
    echo ""
    echo "Commands:"
    echo "  start       - Start all CTF challenges"
    echo "  stop        - Stop all CTF challenges"
    echo "  restart     - Restart all CTF challenges"
    echo "  status      - Show container status"
    echo "  urls        - Display challenge URLs"
    echo "  logs [name] - Show logs (all or specific challenge)"
    echo "  test        - Test connectivity to all challenges"
    echo "  clean       - Stop and remove all containers and volumes"
    echo "  regenerate  - Regenerate docker-compose.yml from challenges"
    echo "  help        - Show this help message"
    echo ""
    echo "Currently managing: $count challenge(s)"
    echo ""
    echo "Examples:"
    echo "  ./ctf-manager.sh start"
    echo "  ./ctf-manager.sh logs weasel_cookie_challenge"
    echo "  ./ctf-manager.sh test"
    echo "  ./ctf-manager.sh regenerate"
    echo ""
}

clean_all() {
    echo -e "${YELLOW}Cleaning up all containers, networks, and volumes...${NC}"
    docker compose down -v
    echo -e "${GREEN}✓ Cleanup complete!${NC}"
}

regenerate_compose() {
    echo -e "${BLUE}Regenerating docker-compose.yml...${NC}"
    if [ -f "$SCRIPT_DIR/generate-compose.py" ]; then
        python3 "$SCRIPT_DIR/generate-compose.py"
        echo -e "${GREEN}✓ docker-compose.yml regenerated!${NC}"
    else
        echo -e "${RED}✗ generate-compose.py not found!${NC}"
        exit 1
    fi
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
    status)
        show_status
        ;;
    urls)
        show_urls
        ;;
    logs)
        show_logs "$2"
        ;;
    test)
        test_connectivity
        ;;
    clean)
        clean_all
        ;;
    regenerate|regen)
        regenerate_compose
        ;;
    help|*)
        show_help
        ;;
esac

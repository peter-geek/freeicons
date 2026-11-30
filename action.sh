#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAGE_NAME="freeicons"
CONTAINER_NAME="freeicons"
HOST_PORT="4200"
SITE_URL_DEFAULT="https://freeicons.neuralnetltd.com/"
STORAGE_DIR="$PROJECT_DIR/storage"
LOGFILE="$PROJECT_DIR/log.txt"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOGFILE"
}

cd "$PROJECT_DIR" || {
    echo "Directory not found: $PROJECT_DIR"
    exit 1
}

echo "Initializing freeicons deploy ..." > "$LOGFILE"

SUDO=""
if [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null 2>&1; then
    SUDO="sudo"
fi

pick_docker() {
    DOCKER=""
    command -v docker >/dev/null 2>&1 || return 1
    if docker info >/dev/null 2>&1; then
        DOCKER="docker"
        return 0
    fi
    if [ -n "$SUDO" ] && $SUDO docker info >/dev/null 2>&1; then
        DOCKER="$SUDO docker"
        return 0
    fi
    return 1
}

disable_broken_apt_sources() {
    for f in /etc/apt/sources.list.d/*; do
        [ -e "$f" ] || continue
        case "$f" in
            *.disabled|*.bak) continue ;;
        esac
        if grep -Eqi 'ookla|speedtest-cli' "$f" 2>/dev/null; then
            log "Disabling broken apt source $f"
            $SUDO mv "$f" "${f}.disabled" || true
        fi
    done
}

start_docker_daemon() {
    $SUDO systemctl enable docker >/dev/null 2>&1 || true
    $SUDO systemctl start docker >/dev/null 2>&1 || $SUDO service docker start >/dev/null 2>&1 || true
    if [ -n "$SUDO" ]; then
        $SUDO usermod -aG docker "$(id -un)" >/dev/null 2>&1 || true
    fi
}

install_docker() {
    log "Docker not found or not running. Installing Docker ..."
    if [ -z "$SUDO" ] && [ "$(id -u)" -ne 0 ]; then
        log "Need root or sudo to install Docker."
        exit 1
    fi
    if command -v docker >/dev/null 2>&1; then
        log "Docker is installed but not running; starting it ..."
        start_docker_daemon
        return
    fi
    if command -v apt-get >/dev/null 2>&1; then
        export DEBIAN_FRONTEND=noninteractive
        disable_broken_apt_sources
        $SUDO apt-get update -y || true
        $SUDO apt-get install -y ca-certificates curl gnupg || true
    fi
    if curl -fsSL https://get.docker.com | $SUDO sh; then
        log "Installed Docker with get.docker.com."
    elif command -v apt-get >/dev/null 2>&1 && $SUDO apt-get install -y docker.io; then
        log "Installed the docker.io package."
    else
        log "Docker install failed."
        exit 1
    fi
    start_docker_daemon
}

if ! pick_docker; then
    install_docker
    for _ in 1 2 3 4 5 6 7 8 9 10; do
        pick_docker && break
        sleep 3
    done
    if [ -z "$DOCKER" ]; then
        log "Docker daemon is not reachable."
        exit 1
    fi
fi
log "Using: $DOCKER"

log "Preparing storage at $STORAGE_DIR (existing data is kept) ..."
mkdir -p "$STORAGE_DIR/geo" || $SUDO mkdir -p "$STORAGE_DIR/geo" || {
    log "Could not create $STORAGE_DIR"
    exit 1
}
if [ -f "$STORAGE_DIR/visits.sqlite" ]; then
    log "Keeping existing database: $(du -h "$STORAGE_DIR/visits.sqlite" | cut -f1)"
else
    log "No database yet; the site will create $STORAGE_DIR/visits.sqlite."
fi

ENV_FILE="$PROJECT_DIR/.env"
touch "$ENV_FILE"
chmod 600 "$ENV_FILE" 2>/dev/null || true
sed -i 's/\r$//' "$ENV_FILE" "$PROJECT_DIR/Dockerfile" "$PROJECT_DIR/.dockerignore" 2>/dev/null || true
if ! grep -q '^FREEICONS_SITE_URL=.\+' "$ENV_FILE"; then
    sed -i '/^FREEICONS_SITE_URL=/d' "$ENV_FILE"
    echo "FREEICONS_SITE_URL=$SITE_URL_DEFAULT" >> "$ENV_FILE"
fi

log "Building image $IMAGE_NAME ..."
$DOCKER build -t "$IMAGE_NAME" "$PROJECT_DIR" >> "$LOGFILE" 2>&1 || {
    log "Docker build failed. See $LOGFILE"
    tail -n 40 "$LOGFILE"
    exit 1
}

free_port() {
    $DOCKER rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true
    holders="$($DOCKER ps -aq --filter "publish=${HOST_PORT}" 2>/dev/null || true)"
    if [ -n "$holders" ]; then
        log "Removing other containers on port $HOST_PORT: $holders"
        $DOCKER rm -f $holders >/dev/null 2>&1 || true
    fi
    if command -v ss >/dev/null 2>&1 && ss -lnt | grep -qE ":${HOST_PORT}\\b"; then
        log "Port $HOST_PORT still in use; stopping the process bound to it."
        if command -v fuser >/dev/null 2>&1; then
            $SUDO fuser -k "${HOST_PORT}/tcp" >/dev/null 2>&1 || true
        elif command -v lsof >/dev/null 2>&1; then
            pid="$(lsof -t -iTCP:${HOST_PORT} -sTCP:LISTEN 2>/dev/null || true)"
            [ -n "$pid" ] && $SUDO kill -9 $pid >/dev/null 2>&1 || true
        fi
        sleep 1
    fi
}

log "Replacing container $CONTAINER_NAME on port $HOST_PORT ..."
free_port

$DOCKER run -d \
    --name "$CONTAINER_NAME" \
    --restart unless-stopped \
    -p "${HOST_PORT}:80" \
    -v "$STORAGE_DIR:/var/www/storage" \
    --env-file "$ENV_FILE" \
    "$IMAGE_NAME" >/dev/null || {
    log "Failed to start $CONTAINER_NAME."
    $DOCKER logs "$CONTAINER_NAME" 2>/dev/null | tail -n 40 || true
    exit 1
}

log "Giving Apache (www-data) and $(id -un) read/write access to storage ..."
$DOCKER exec -u 0 "$CONTAINER_NAME" sh -c \
    'chgrp -R www-data /var/www/storage && chmod -R g+rwX /var/www/storage && find /var/www/storage -type d -exec chmod g+s {} +' || {
    log "Could not set storage permissions."
    exit 1
}
if [ -n "$SUDO" ] || [ "$(id -u)" -eq 0 ]; then
    $SUDO usermod -aG www-data "$(id -un)" >/dev/null 2>&1 || true
fi

log "Checking the database opens for reads and writes ..."
$DOCKER exec -u www-data "$CONTAINER_NAME" php -r '
require "/var/www/html/inc/config.php";
require "/var/www/html/inc/stats.php";
$db = nn_db();
$db->exec("BEGIN IMMEDIATE");
$db->exec("ROLLBACK");
echo "visits recorded so far: ", $db->query("SELECT COUNT(*) FROM visits")->fetchColumn(), "\n";
' 2>&1 | tee -a "$LOGFILE"
if [ "${PIPESTATUS[0]}" -ne 0 ]; then
    log "Database is not writable from the container."
    exit 1
fi

if $DOCKER exec "$CONTAINER_NAME" test -s /var/www/storage/geo/geo4.bin; then
    log "Country database present."
else
    log "Downloading the country database (about 20 seconds) ..."
    $DOCKER exec -u www-data "$CONTAINER_NAME" php /var/www/html/inc/geo-build.php 2>&1 | tee -a "$LOGFILE" || \
        log "Country database download failed; the site will retry on its own."
fi

sleep 2
if ! $DOCKER ps --filter "name=^${CONTAINER_NAME}$" --filter "status=running" --format '{{.Names}}' | grep -q "$CONTAINER_NAME"; then
    log "Container did not stay running."
    $DOCKER logs "$CONTAINER_NAME" 2>/dev/null | tail -n 40 || true
    exit 1
fi

code="$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:${HOST_PORT}/api/stats" 2>/dev/null || echo 000)"
if [ "$code" = "200" ]; then
    log "Traffic API answers 200."
else
    log "Traffic API answered $code. Recent container logs:"
    $DOCKER logs "$CONTAINER_NAME" 2>&1 | tail -n 30 | tee -a "$LOGFILE"
    exit 1
fi

log "freeicons deploy finished: container $CONTAINER_NAME on port $HOST_PORT, data in $STORAGE_DIR."

#!/usr/bin/env bash
# Patreon API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Patreon API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh explore podcasts              # 分类 / a category
#   bash examples/curl.sh profile "<creator vanity>"    # 创作者短名 / a creator vanity name
#   bash examples/curl.sh user_posts "<creator vanity>"
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <explore|profile|user_posts> <value>"}
value=${2:?"value: a category or a creator vanity name"}

case "$action" in
  explore)              params="{\"category\":\"$value\"}" ;;
  profile | user_posts) params="{\"username\":\"$value\"}" ;;
  *) echo "unknown action: $action (use explore, profile or user_posts)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"patreon\",\"action\":\"$action\",\"params\":$params}"
echo

r=$1; h=0; b=0; people=""
for p in $(gh pr list -R $r --state merged --limit 25 --json number,author --jq '.[]|"\(.number):\(.author.login)"'); do
  n=${p%%:*}; a=${p#*:}
  for u in $(gh api "repos/$r/pulls/$n/comments?per_page=100" --jq '.[]|select(.in_reply_to_id==null)|.user.login+"|"+.user.type' 2>/dev/null); do
    l=${u%%|*}; t=${u#*|}; [ "$l" = "$a" ] && continue
    if [ "$t" = "Bot" ]; then b=$((b+1)); else h=$((h+1)); people="$people $l"; fi
  done
done
echo "$r human=$h bot=$b reviewers=$(echo $people | tr ' ' '\n' | sort -u | grep -c .)"

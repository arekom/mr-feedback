# usage: learn.sh name repokey model
n=$1; k=$2; M=$3
sed -e "s|REPOKEY|$k|g" -e "s|LEARNFILE|$n-learn.md|g" learn-prompt.md > $n-prompt-$M.md
echo "
The file is long: read it in parts with the Read tool's offset and limit until you reach its last line, and don't start on the rules before you have read all of it." >> $n-prompt-$M.md
claude -p --restricted --model $M --max-budget-usd 6 --plugin-dir ~/Code/mr-feedback/plugins/mr-feedback --tools Read,Skill,Glob,Grep --output-format json -- "$(cat $n-prompt-$M.md)" > $n-learn-$M.json 2>$n-learn-$M.err
echo "$n learn $M: $(jq -r '"$\(.total_cost_usd) error \(.is_error)"' $n-learn-$M.json)"

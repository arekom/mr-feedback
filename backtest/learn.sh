# usage: learn.sh name repokey model
# Optional: PLUGIN=<plugin folder> to run another copy of the plugin, TAG=<suffix> to keep its outputs apart.
n=$1; k=$2; M=$3; P=${PLUGIN:-"$(cd .. && pwd)/plugins/mr-feedback"}; o=$n${TAG:-}
sed -e "s|REPOKEY|$k|g" -e "s|LEARNFILE|$n-learn.md|g" learn-prompt.md > $o-prompt-$M.md
echo "
The file is long: read it in parts with the Read tool's offset and limit until you reach its last line, and don't start on the rules before you have read all of it." >> $o-prompt-$M.md
claude -p --restricted --model $M --max-budget-usd 6 --plugin-dir "$P" --tools Read,Skill,Glob,Grep --output-format json -- "$(cat $o-prompt-$M.md)" > $o-learn-$M.json 2>$o-learn-$M.err
echo "$o learn $M: error $(jq -r '.is_error' $o-learn-$M.json)"

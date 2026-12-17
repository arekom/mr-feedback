# One project end to end after prep.py: learn on both models, pull out the rules, then judge with Fable and, as a cross-check, Sonnet.
# usage: run.sh name repokey     e.g. run.sh cargo github.com/rust-lang/cargo
n=$1; k=$2; J=claude-fable-5-2
bash learn.sh $n $k sonnet & bash learn.sh $n $k $J & wait
python3 -I match.py $n sonnet && python3 -I match.py $n $J && python3 -I one.py $n || exit 1
P="$(sed "s|ONEFILE|$n-one.md|" one-prompt.md)"
claude -p --restricted --model $J --max-budget-usd 8 --tools Read --output-format json -- "$P" > $n-one-out.json 2>$n-one.err &
claude -p --restricted --model sonnet --max-budget-usd 8 --tools Read --output-format json -- "$P" > $n-one-sonnet.json 2>$n-one-sonnet.err &
wait
echo "$n judged: fable error $(jq .is_error $n-one-out.json), sonnet error $(jq .is_error $n-one-sonnet.json)"

# usage: collect-prep.sh name owner/repo
python3 -I collect.py $2 150 $1.json 2>$1.collect.log && python3 -I prep.py $1 > $1.prep.log 2>&1; echo "$1 $(tail -1 $1.collect.log)"

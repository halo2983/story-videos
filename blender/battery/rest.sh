cd /home/claude/rb; echo $1 | tr ' ' '\n' | timeout ${2:-560} xargs -P2 -I{} sh -c 'python3 film.py {} >full_{}.log 2>&1'; ls fr/*[0-9].jpg | wc -l

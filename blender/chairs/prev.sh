cd /home/claude/r13; echo $1 | tr " " "\n" | xargs -P2 -I{} sh -c 'python3 film.py {} --w 216 --spp 3 --step ${ST:-3} --out pv >st/pl{} 2>&1 || echo FAIL {}'; echo pvdone >> pv.log

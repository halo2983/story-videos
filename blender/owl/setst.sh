# setst.sh "shots" "times" out : small test pictures of any shots, 8 to a sheet
cd /home/claude/r11; bash stills.sh "$1" "$2" 324 4 2>&1 | grep FAIL; cp sheet.jpg "$3"

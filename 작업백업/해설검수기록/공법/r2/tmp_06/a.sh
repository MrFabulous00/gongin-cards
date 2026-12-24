#!/bin/bash
# a.sh file art lines
J=/tmp/claude-0/s/364942225450/scratchpad/gb
grep -n -A"${3:-20}" "^ *$2" $J/법조문/$1.txt | cut -c1-1200

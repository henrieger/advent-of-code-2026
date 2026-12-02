#!/usr/bin/env bash
top_ids=($(sort input.txt | uniq -c | sort -n | tail -n3 | tr -s ' ' | cut -d' ' -f3))
echo $(( top_ids[0] * top_ids[1] * top_ids[2] )) 


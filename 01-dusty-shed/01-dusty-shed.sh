#!/usr/bin/env bash

declare -A ids

while read i; do
  ids[$i]=$((ids[$i] + 1))
done < input.txt

declare -a top_ids

for i in {0..2}; do
  top_id=0
  top_value=0

  for id in ${!ids[@]}; do
    value=${ids[$id]}
    if [[ $value > $top_value ]]; then
      top_id=$id
      top_value=$value
    fi
  done

  top_ids[$i]=$top_id
  unset ids[$top_id]
done

echo $(( top_ids[0] * top_ids[1] * top_ids[2] ))

#!/usr/bin/env bash

declare -A ids

while read i; do
  ids[$i]=$((ids[$i] + 1))
done < input.txt

declare -a bottom_ids

for i in {0..2}; do
  bottom_id=0
  bottom_value=999

  for id in ${!ids[@]}; do
    value=${ids[$id]}
    if [[ $value < $bottom_value ]]; then
      bottom_id=$id
      bottom_value=$value
    fi
  done

  bottom_ids[$i]=$bottom_id
  unset ids[$bottom_id]
done

echo $(( bottom_ids[0] * bottom_ids[1] * bottom_ids[2] ))

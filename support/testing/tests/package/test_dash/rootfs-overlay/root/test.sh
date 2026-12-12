#!/bin/dash

sum() {
	total=0
	for i in "$@"; do
		total=$((total + i))
	done
	echo "sum=${total}"
}

kind() {
	case "$1" in
	*[!0-9]*) echo word ;;
	*) echo number ;;
	esac
}

sum $(seq 1 10)

name="file.tar.gz"
echo "${name%.*}"
echo "${name##*.}"

kind 123
kind abc

joined=""
while read -r line; do
	joined="${joined:+${joined} }${line}"
done <<HEREDOC
line1
line2
HEREDOC
echo "${joined}"

echo "dash test OK"

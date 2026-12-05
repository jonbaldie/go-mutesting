# print_diff prints the mutation diff unless go-mutesting was run with
# --no-diffs, which it forwards as MUTATE_NO_DIFFS=true. Only the bundled
# scripts honour the variable; arbitrary custom exec commands may print
# their own output.
print_diff() {
	if [ "$MUTATE_NO_DIFFS" != true ]; then echo "$GOMUTESTING_DIFF"; fi
}

finish_test_run() {
	local outcome=$GOMUTESTING_RESULT
	if [ "$outcome" -eq 1 ] && [[ "$GOMUTESTING_TEST" == "go: "* && "$GOMUTESTING_TEST" != *$'\nFAIL'* ]]; then
		printf '%s\n' "$GOMUTESTING_TEST" >&2
		exit 3
	fi
	if [ "$outcome" -eq 1 ] && echo "$GOMUTESTING_TEST" | grep -q '\[build failed\]\|\[setup failed\]'; then
		outcome=2
	fi
	case "$outcome" in
	0)
		print_diff
		exit 1
		;;
	1)
		if [ "$MUTATE_DEBUG" = true ]; then print_diff; fi
		exit 0
		;;
	2)
		if [ "$MUTATE_VERBOSE" = true ]; then echo "Mutation did not compile"; fi
		if [ "$MUTATE_DEBUG" = true ]; then print_diff; fi
		exit 2
		;;
	*)
		echo "Unknown exit code"
		print_diff
		exit "$outcome"
		;;
	esac
}

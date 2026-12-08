#!/bin/bash
# Runs train.py with every CSV in data/tests and checks the result:
#   ok_*.csv   -> must train and save the thetas
#   err_*.csv  -> must stop with an "Error: ..." message (never a Python traceback)
# Usage: ./run_tests.sh   (or: make test)

PY=${PY:-env/bin/python}
LR=${LR:-0.1}
ITER=${ITER:-1000}
DATA=${DATA:-data/data.csv}
RESULTS=data/results.csv

GREEN="\033[32m"
RED="\033[31m"
GREY="\033[90m"
BOLD="\033[1m"
RESET="\033[0m"

passed=0
failed=0

# check <ok|err> <file>
check() {
    expected=$1
    file=$2
    name=$(basename "$file" .csv)
    output=$("$PY" train.py "$LR" "$ITER" "$file" 2>&1)
    status=$?
    last_line=$(echo "$output" | tail -n 1)

    if [ "$expected" = "ok" ] && [ $status -eq 0 ]; then
        thetas=$(tail -n 1 "$RESULTS" | awk -F, '{ printf "θ0 = %.4f   θ1 = %.6f", $1, $2 }')
        printf "  ✅ %-26s ${GREY}%s${RESET}\n" "$name" "$thetas"
        passed=$((passed + 1))
    elif [ "$expected" = "err" ] && [ $status -ne 0 ] && ! echo "$output" | grep -q "Traceback"; then
        printf "  ✅ %-26s ${GREY}%s${RESET}\n" "$name" "$last_line"
        passed=$((passed + 1))
    else
        if [ "$expected" = "ok" ]; then
            reason="should train, but got:"
        else
            reason="should print an Error message, but got:"
        fi
        printf "  ❌ ${RED}%-26s %s${RESET}\n" "$name" "$reason"
        printf "     ${RED}%s${RESET}\n" "${last_line:-(nothing)}"
        failed=$((failed + 1))
    fi
}

printf "\n${BOLD}🟢 Should train${RESET}\n"
for file in data/tests/ok_*.csv; do
    check ok "$file"
done

printf "\n${BOLD}🔴 Should fail with a clear error${RESET}\n"
for file in data/tests/err_*.csv; do
    check err "$file"
done
check err "not_found.csv"
check err "data/tests"

# Leave the real thetas in results.csv, not the ones from the last test
"$PY" train.py "$LR" "$ITER" "$DATA" > /dev/null 2>&1

total=$((passed + failed))
if [ $failed -eq 0 ]; then
    printf "\n${GREEN}${BOLD}🎉 All tests passed (%d/%d)${RESET}\n\n" "$passed" "$total"
else
    printf "\n${RED}${BOLD}💥 %d of %d tests failed${RESET}\n\n" "$failed" "$total"
    exit 1
fi

#!/bin/bash
# Runs train.py with every CSV in tests/data and checks the result:
#   ok_*.csv   -> must train and save the thetas
#   err_*.csv  -> must stop with an "Error: ..." message (never a Python traceback)
# Then runs predict.py with different results.csv files and typed mileages.
# Usage: make -C tests   (or: bash tests/run_tests.sh)

# Always run from the project root, wherever the script is called from
cd "$(dirname "$0")/.." || exit 1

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
for file in tests/data/ok_*.csv; do
    check ok "$file"
done

printf "\n${BOLD}🔴 Should fail with a clear error${RESET}\n"
for file in tests/data/err_*.csv; do
    check err "$file"
done
check err "not_found.csv"
check err "tests/data"

# checkPredict <ok|err> <name> <results.csv content> <typed mileage> <text the output must contain>
#   results content: "none" = no file, "trained" = trained with data.csv, "dir" = a folder, else the file text
checkPredict() {
    expected=$1
    name=$2
    results=$3
    mileage=$4
    mustContain=$5

    rm -rf "$RESULTS"
    case "$results" in
        none)    ;;
        trained) "$PY" train.py "$LR" "$ITER" "$DATA" > /dev/null 2>&1 ;;
        dir)     mkdir "$RESULTS" ;;
        *)       printf "$results" > "$RESULTS" ;;
    esac

    output=$(printf "%s" "$mileage" | "$PY" predict.py 2>&1)
    status=$?
    last_line=$(echo "$output" | tail -n 1 | sed "s/^Enter the car's mileage (km): //")
    rm -rf "$RESULTS"

    if { [ "$expected" = "ok" ] && [ $status -eq 0 ]; } || { [ "$expected" = "err" ] && [ $status -ne 0 ]; } \
        && echo "$output" | grep -qF "$mustContain" && ! echo "$output" | grep -q "Traceback"; then
        printf "  ✅ %-26s ${GREY}%s${RESET}\n" "$name" "$last_line"
        passed=$((passed + 1))
    else
        printf "  ❌ ${RED}%-26s expected '%s', but got:${RESET}\n" "$name" "$mustContain"
        printf "     ${RED}%s${RESET}\n" "${last_line:-(nothing)}"
        failed=$((failed + 1))
    fi
}

printf "\n${BOLD}🔮 Predict${RESET}\n"
checkPredict ok  "untrained (no results)"   none      "100000"  "0.00€"
checkPredict ok  "trained 100000 km"        trained   "100000"  "6354.70€"
checkPredict ok  "trained 0 km"             trained   "0"       "8499.60€"
checkPredict ok  "spaces around input"      trained   "  42  "  "8498.70€"
checkPredict ok  "out of range 500000 km"   trained   "500000"  "Can't estimate"
checkPredict err "mileage not a number"     trained   "patata"  "must be a number"
checkPredict err "negative mileage"         trained   "-5"      "0 or greater"
checkPredict err "infinite mileage"         trained   "inf"     "0 or greater"
checkPredict err "no input (Ctrl+D)"        trained   ""        "no mileage entered"
checkPredict err "results: empty"           ""        "1"       "invalid format"
checkPredict err "results: header only"     "theta0,theta1\n"            "1"  "invalid format"
checkPredict err "results: text"            "theta0,theta1\na,b\n"       "1"  "must be numbers"
checkPredict err "results: nan"             "theta0,theta1\nnan,1\n"     "1"  "finite numbers"
checkPredict err "results: 3 columns"       "theta0,theta1\n1,2,3\n"     "1"  "Error:"
checkPredict err "results: is a folder"     dir       "1"       "Is a directory"

# Leave the real thetas in results.csv, not the ones from the last test
"$PY" train.py "$LR" "$ITER" "$DATA" > /dev/null 2>&1

total=$((passed + failed))
if [ $failed -eq 0 ]; then
    printf "\n${GREEN}${BOLD}🎉 All tests passed (%d/%d)${RESET}\n\n" "$passed" "$total"
else
    printf "\n${RED}${BOLD}💥 %d of %d tests failed${RESET}\n\n" "$failed" "$total"
    exit 1
fi

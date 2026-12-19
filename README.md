# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the make.fun bounty `u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` (Python 3, standard library only) writes a Node.js 22 program to
`/output/entry.txt`. That program reads a JSON array of objects from stdin,
keeps the first record for each `id`, sorts the surviving records by
ascending numeric `id` (negatives handled numerically, exact comparisons for
large safe integers), and writes the resulting JSON array to stdout with
every field preserved exactly.

Run it with:

```sh
python3 main.py
echo '[{"id":2},{"id":-1},{"id":2,"dup":true}]' | node /output/entry.txt
# [{"id":-1},{"id":2}]
```

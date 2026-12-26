# todo-cli sample

A small todo CLI: `add`, `list`, `done`, `remove`, persisted to a JSON file.
No network, no secrets, deterministic output.

## Run

Run from this directory so `todos.json` is created next to `main.zp`:

```bash
cd examples/todo-cli
TODO_CMD=add    TODO_ARG="buy milk" zepa run main.zp
TODO_CMD=list                       zepa run main.zp   # default command
TODO_CMD=done   TODO_ARG=1          zepa run main.zp
TODO_CMD=remove TODO_ARG=1          zepa run main.zp
```

Set `TODO_FILE=path.json` to use a different store file (default `todos.json`).

## Session transcript

Real output from Zepa 2.12.0 (native), starting with no `todos.json`:

```text
$ TODO_CMD=add TODO_ARG="buy milk" zepa run main.zp
added 1: buy milk
$ TODO_CMD=add TODO_ARG="write the README" zepa run main.zp
added 2: write the README
$ TODO_CMD=list zepa run main.zp
[ ] 1. buy milk
[ ] 2. write the README
0/2 done
$ TODO_CMD=done TODO_ARG=1 zepa run main.zp
done 1: buy milk
$ TODO_CMD=list zepa run main.zp
[x] 1. buy milk
[ ] 2. write the README
1/2 done
$ cat todos.json
{"next_id":3,"todos":[{"done":true,"id":1,"title":"buy milk"},{"done":false,"id":2,"title":"write the README"}]}
```

## JSON file shape

```json
{
  "next_id": 3,
  "todos": [
    {"done": true, "id": 1, "title": "buy milk"},
    {"done": false, "id": 2, "title": "write the README"}
  ]
}
```

- `next_id` — id given to the next `add`. Ids are never reused, even after `remove`.
- `todos` — kept in insertion order, which is ascending `id`; `list` prints in that order.
- Each todo: `id` (number), `title` (text), `done` (bool). Keys are written sorted by
  `json()`, so the file contents are stable for the same sequence of commands.

## Limitations

- `zepa run` does not forward extra command-line arguments to guest code yet, so the
  command and its argument come from the `TODO_CMD` / `TODO_ARG` environment variables.
- Errors (unknown id, missing title, unknown command) print a message but still exit 0.

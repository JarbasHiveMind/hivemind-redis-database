# AGENTS.md: `hivemind-redis-database`

A client database for hivemind-core that keeps the client records in Redis or
Redis Cluster. It implements the `AbstractRemoteDB` contract of
hivemind-plugin-manager. The entry point is `hivemind-redis-db-plugin` in the
`hivemind.database` group. User docs start at `docs/index.md`.

## Map

- `hivemind_redis_database/__init__.py`: the `RedisDB` dataclass.
- `hivemind_redis_database/migration.py`: the `hivemind-redis-migrate-cluster` command.
- `hivemind_redis_database/version.py`: written by the release workflow. Do not edit.
- `tests/`: unit tests on fake clients. `tests/e2e/`: tests with hivemind-core.
  `tests/test_two_writers.py` needs a Redis server, `REDIS_HOST` and `REDIS_PORT`.
  Without `REDIS_HOST` it is skipped. `two-writers.yml` runs it.
- `docs/`: `index.md`, `configuration.md`, `operations.md`, `cluster_consistency.md`, `architecture.md`.

## Set up and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/python -m pytest tests -q
```

The server tests in `tests/test_integration.py` need a Redis server,
`REDIS_TEST_MODE`, `REDIS_HOST` and `REDIS_PORT`. Without `REDIS_TEST_MODE` they
are skipped, and no CI workflow sets it. Say this in a pull request that
changes cluster detection, RediSearch or the migration tool. Lint is Ruff,
through `lint.yml`.

## Rules for the code

- `get_client_by_api_key` runs on each connection. A cache error falls back to
  the record. It never admits a client that the record does not admit.
- A cached admission record counts only when its `api_key` equals the key of the
  lookup. Each write of a client drops the records that it changes, except
  `touch_item` and the schema migration. `touch_item` changes only `last_seen`,
  so the `last_seen` of a cached record can be old. Read the client by id to get
  the stored value.
- Build keys with `_key()` and its helpers. Never put an access key or a name in
  a `SCAN` pattern.
- Legacy cluster mode has no multi-key transaction and no admission cache.
- A revoked record keeps only its `client_id` and the key `revoked`. Iteration,
  `len()`, `get_client_by_id` and `refresh` include it, because hivemind-core
  closes a revoked client when it reads this record. `get_client_by_api_key` and
  `search_by_value` leave it out.
- `len()` raises when it cannot read the count. A wrong `0` lets an added client
  replace an existing one.
- Each access field must survive serialization.
- `sync()` is the repair path. Keep it correct when you add a derived key.
- A regression test fails before the fix and passes after it.

## Rules for dependencies and git

- Use `uv`. Use floor pins, no lockfile, no install from git.
- Work on a branch from `dev`. Open a draft pull request into `dev`.
- Use conventional commits. `feat:` is only for a feature that a user can see.
- Each pull request body starts with the AI disclosure line when an agent wrote it.

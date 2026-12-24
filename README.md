# hivemind-redis-database
<!-- agent-hint
covers: what the package is, how to install it and select it in hivemind-core
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' README.md
see: docs/index.md
-->

A client database for [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) that keeps the client records in Redis or Redis Cluster. Use it when several hivemind-core processes or hosts share one client list.

## Install

```bash
uv pip install --prerelease=allow hivemind-redis-database
```

You need a Redis server. redis-py supports Redis 7.2 and later. The `fast` extra adds `meteorjson` to decode records faster. The package needs Python 3.11 or later, and hivemind-core needs 3.11 or later.

## Quickstart

With a Redis server on `127.0.0.1:6379`:

```bash
uv pip install --prerelease=allow hivemind-core hivemind-redis-database
hpm set database hivemind-redis-db-plugin
hivemind-core add-client --name kitchen \
  --allow ovos.utterance.handle --allow recognizer_loop:utterance
```

`add-client` prints the access key and the password for the satellite. The example grants the two topic names of an utterance, because hivemind-core admits only the exact name that a client sends.

`hpm set` writes the choice to `~/.config/hivemind-core/server.json`. You can also write it by hand:

```json
{
  "database": {
    "module": "hivemind-redis-db-plugin",
    "hivemind-redis-db-plugin": {
      "name": "clients",
      "subfolder": "hivemind-core",
      "host": "127.0.0.1",
      "port": 6379
    }
  }
}
```

Restart hivemind-core after you change the backend.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Overview](docs/index.md) | A Python example and a comparison of the three database backends |
| [Configuration](docs/configuration.md) | All settings, TLS and Redis Cluster |
| [Operations](docs/operations.md) | Backup, repair, moves between backends and troubleshooting |
| [Cluster](docs/cluster_consistency.md) | Transactions in Redis Cluster and the move to a hash tag |
| [Architecture](docs/architecture.md) | Keys, lookups, caches, schema migration and methods |
| [HiveMind community docs: database backends](https://jarbashivemind.github.io/HiveMind-community-docs/concepts/databases/) | How hivemind-core selects SQLite, JSON or Redis |

## License

Apache 2.0.

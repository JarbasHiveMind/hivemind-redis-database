# hivemind-redis-database documentation
<!-- agent-hint
covers: the reading order of the docs, a library example and the choice of backend
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' docs/index.md
see: configuration.md
-->

Share the client records of several HiveMind servers in one Redis.

A lookup by access key reads one Redis key when the admission record is in the cache.

## Quickstart

```bash
uv pip install --prerelease=allow hivemind-redis-database
```

Use an empty Redis server on `127.0.0.1:6379`. The example writes the record with `client_id` 1 and replaces a record that has this id.

```python
from hivemind_plugin_manager import DatabaseFactory
from hivemind_plugin_manager.database import Client

db = DatabaseFactory.create("hivemind-redis-db-plugin",
                            host="127.0.0.1", port=6379)
db.add_item(Client(client_id=1, api_key="hall-key", name="hall",
                   allowed_types=["ovos.utterance.handle"]))

found = db.get_client_by_api_key("hall-key")
print(found.client_id, found.name, found.allowed_types)

db.delete_item(found)  # revoke
print(db.get_client_by_api_key("hall-key"))
print(db.get_client_by_id(1).api_key, len(db))
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | Select the backend, set TLS and cluster mode |
| [Operations](operations.md) | Back up, repair, move and troubleshoot |
| [Cluster](cluster_consistency.md) | Move a cluster to one hash slot |
| [Architecture](architecture.md) | Keys, lookups, caches and methods |

## Which database backend

| | JSON | SQLite | Redis |
| :--- | :--- | :--- | :--- |
| Package | [`hivemind-json-db-plugin`](https://github.com/JarbasHiveMind/hivemind-json-db-plugin) | [`hivemind-sqlite-database`](https://github.com/JarbasHiveMind/hivemind-sqlite-database) | [`hivemind-redis-database`](https://github.com/JarbasHiveMind/hivemind-redis-database) |
| `database.module` | `hivemind-json-db-plugin` | `hivemind-sqlite-db-plugin` | `hivemind-redis-db-plugin` |
| Storage | one JSON file | one SQLite file | a Redis server or cluster |
| Encryption at rest | optional, with a `password` setting | optional, SQLCipher with a `password` setting | none in the plugin |
| Default in hivemind-core | only when `clients.json` exists and `clients.db` does not | yes | no |


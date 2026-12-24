# Changelog

## [0.2.0a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.2.0a1) (2026-12-24)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.3a1...0.2.0a1)

**Merged pull requests:**

- feat: keep the changes of two processes that write at the same time [\#68](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/68) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- docs: README, docs index, navigation and agent hints [\#65](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/65) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.1.3a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.3a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.2a1...0.1.3a1)

**Merged pull requests:**

- fix: revoked clients keep no grants, and a copy keeps every id [\#66](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/66) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.1.2a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.2a1) (2026-12-12)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a9...0.1.2a1)

**Merged pull requests:**

- fix: use meteorjson, the patched fork of orjson [\#62](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/62) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.1.1a9](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a9) (2026-11-13)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a8...0.1.1a9)

**Merged pull requests:**

- Update dependency python to 3.15 [\#59](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/59) ([renovate[bot]](https://github.com/apps/renovate))

## [0.1.1a8](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a8) (2026-09-07)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a7...0.1.1a8)

**Merged pull requests:**

- Opt-in in-process TTL cache in front of admission records \(rebased from \#51\) [\#57](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/57) ([JarbasAl](https://github.com/JarbasAl))
- Make the admission-record lifetime configurable [\#52](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/52) ([goldyfruit](https://github.com/goldyfruit))
- Connection tuning: no idle-PING tax, TCP keepalive, optional orjson [\#50](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/50) ([goldyfruit](https://github.com/goldyfruit))

## [0.1.1a7](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a7) (2026-09-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a6...0.1.1a7)

**Merged pull requests:**

- refactor: drop the dead crypto\_key column/field [\#55](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/55) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.1a6](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a6) (2026-09-02)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a5...0.1.1a6)

**Merged pull requests:**

- test: fix e2e cache-invalidation helper to call invalidate\_user [\#53](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/53) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.1a5](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a5) (2026-08-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a4...0.1.1a5)

**Merged pull requests:**

- docs: add AGENTS.md with per-repo agent conventions [\#48](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/48) ([JarbasAl](https://github.com/JarbasAl))
- perf: stop paying for discarded logs on the admission lookup [\#47](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/47) ([goldyfruit](https://github.com/goldyfruit))
- perf: resolve an API key on admission with one command [\#46](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/46) ([goldyfruit](https://github.com/goldyfruit))

## [0.1.1a4](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a4) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a3...0.1.1a4)

## [0.1.1a3](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a3) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a2...0.1.1a3)

## [0.1.1a2](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a2) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.1a1...0.1.1a2)

**Merged pull requests:**

- chore\(ci\): drop the broken, redundant Dependabot config [\#42](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/42) ([JarbasAl](https://github.com/JarbasAl))
- Update actions/setup-python action to v7 [\#37](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/37) ([renovate[bot]](https://github.com/apps/renovate))
- Update dependency python to 3.14 [\#24](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/24) ([renovate[bot]](https://github.com/apps/renovate))

## [0.1.1a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.1a1) (2026-08-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a7...0.1.1a1)

**Merged pull requests:**

- fix: raise default Redis connection pool size from 5 to 50 [\#40](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/40) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.0a7](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a7) (2026-07-31)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a6...0.1.0a7)

**Merged pull requests:**

- docs: rewrite README in Simplified Technical English [\#38](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/38) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.0a6](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a6) (2026-07-16)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a5...0.1.0a6)

**Merged pull requests:**

- Revert unauthorized automated merges \(\#31, \#32, \#33\) [\#35](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/35) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.0a5](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a5) (2026-07-16)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a4...0.1.0a5)

**Merged pull requests:**

- ci: release safely after fork merges [\#33](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/33) ([goldyfruit](https://github.com/goldyfruit))
- fix: advance last\_seen atomically [\#32](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/32) ([goldyfruit](https://github.com/goldyfruit))
- Use indexed API-key lookup and larger Redis pool [\#31](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/31) ([goldyfruit](https://github.com/goldyfruit))

## [0.1.0a4](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a4) (2026-07-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a3...0.1.0a4)

**Merged pull requests:**

- Update actions/checkout action to v7 [\#27](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/27) ([renovate[bot]](https://github.com/apps/renovate))

## [0.1.0a3](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a3) (2026-07-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a2...0.1.0a3)

**Merged pull requests:**

- test: hivescope e2e + CI [\#28](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/28) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.0a2](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a2) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.1.0a1...0.1.0a2)

**Merged pull requests:**

- docs: zero-to-hero README and /docs coverage [\#25](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/25) ([JarbasAl](https://github.com/JarbasAl))

## [0.1.0a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.1.0a1) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.0.4a2...0.1.0a1)

**Merged pull requests:**

- feat\(db\): schema v2 migration — fold legacy blacklist keys into metadata [\#20](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/20) ([JarbasAl](https://github.com/JarbasAl))

## [0.0.4a2](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.0.4a2) (2026-05-20)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.0.4a1...0.0.4a2)

**Merged pull requests:**

- ci: pass PYPI\_TOKEN explicitly, drop secrets:inherit elsewhere [\#21](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/21) ([JarbasAl](https://github.com/JarbasAl))

## [0.0.4a1](https://github.com/JarbasHiveMind/hivemind-redis-database/tree/0.0.4a1) (2026-05-18)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-redis-database/compare/0.0.3...0.0.4a1)

**Merged pull requests:**

- Preserve client metadata \(supersedes \#17\) [\#18](https://github.com/JarbasHiveMind/hivemind-redis-database/pull/18) ([JarbasAl](https://github.com/JarbasAl))



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*

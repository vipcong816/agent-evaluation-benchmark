# data/ — machine-readable benchmark list

**English** | 中文见下

`benchmarks.json` / `benchmarks.csv` — 83 agent benchmarks (29 from Chinese teams, 54 international), mirroring [docs/08](../docs/en/08-china-and-international-benchmarks.md) and [docs/10](../docs/en/10-international-benchmarks.md). Updated 2026-12-14.

**Schema** (per entry):

| field | values | meaning |
| --- | --- | --- |
| `name` | string | benchmark name |
| `origin` | `china` / `international` | leading team origin (HK-led counts as china) |
| `institution` | string | lead institution(s) |
| `year` | int | first release year |
| `domain` | string | capability domain (coding, web, tool-use, safety, …) |
| `size` | string | task/question count ("—" if not public) |
| `metric` | string | headline scoring method |
| `status` | `active` / `classic` / `saturated` / `deprecated` / `caution` | maintenance & trust status as of 2026-12 |
| `url` | string | official repo/site ("" if none) |

**Analysis built on this data**: [doc 08 §8.5 — landscape analysis](../docs/en/08-china-and-international-benchmarks.md) (yearly explosion, origin/domain/status breakdowns, six takeaways).

**Example usage:**

```python
import json
benchmarks = json.load(open("benchmarks.json", encoding="utf-8"))["benchmarks"]
active_coding = [b["name"] for b in benchmarks
                 if b["domain"].startswith("coding") and b["status"] == "active"]
```

Contributions: edit `benchmarks.json` and regenerate the CSV (`python -c "..."` — see git history) or just edit both. Follow the same conventions as [CONTRIBUTING.md](../CONTRIBUTING.md).

---

`benchmarks.json` / `benchmarks.csv` —— 83 个 Agent 基准（国内团队 29 个、国际 54 个），与 [08 篇](../docs/08-国内外Agent基准数据集.md)、[10 篇](../docs/10-英文基准数据集详解.md) 对应，更新于 2026-12-14。字段含义见上表。欢迎 PR 补充（保持 JSON 与 CSV 一致）。

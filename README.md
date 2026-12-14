# tldrforge

**Faithful summaries that keep the numbers, names, and caveats.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](cli.py)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-green.svg)](cli.py)

Summaries fail when they smooth away the one number that mattered. tldrforge extracts claims, figures, and caveats first, then compresses — and checks the result against the source.

## Demo

Input:

```text
A 2,000-word report on city bike lanes (sample in examples/).
```

Output (abridged):

```text
TL;DR: ...
Key points: ...
Numbers kept: 38% / 12 km / 2027
Caveats: pilot area only; winter data missing
```

## Quick start

No dependencies. Python 3.9+ and your own API key (any OpenAI-compatible endpoint).

```bash
git clone https://github.com/yunkuaichuang/tldrforge.git
```

```bash
cd tldrforge
```

Offline demo, no key, no network:

```bash
python3 cli.py --input examples/sample.txt --offline
```

Real run with your own key:

```bash
export TLDRFORGE_API_KEY=your-key-here
```

```bash
python3 cli.py --input examples/sample.txt
```

```bash
python3 cli.py --input examples/sample.txt --dry-run
```

Configuration is environment-only (see [.env.example](.env.example); never commit a real key): `TLDRFORGE_API_KEY`, `TLDRFORGE_BASE_URL` (default `https://api.openai.com/v1`), `TLDRFORGE_MODEL` (default `gpt-4o-mini`).

## Method

1. **Extract before compressing.** Extract before compressing.
2. **Keep numbers, names, dates verbatim.** Keep numbers, names, dates verbatim.
3. **Caveats are content, not footnotes.** Caveats are content, not footnotes.
4. **One claim per bullet.** One claim per bullet.
5. **Check every summary line against the source.** Check every summary line against the source.
6. **Length follows the reader's decision, not a ratio.** Length follows the reader's decision, not a ratio.

Full write-up: [docs/method.md](docs/method.md). Templates: [prompts/](prompts/). Examples: [examples/](examples/).

## Use as an Agent Skill

[SKILL.md](SKILL.md) is self-contained. Drop it into your agent's skills directory or paste it into the system prompt.

## More creator tools

- [titleforge](https://github.com/yunkuaichuang/titleforge) — angle-first headline generator
- [de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone) — rewrite AI drafts into natural human voice
- [benchmark-teardown](https://github.com/yunkuaichuang/benchmark-teardown) — teardown viral posts into reusable structure
- [outlineforge](https://github.com/yunkuaichuang/outlineforge) — Structure-first outline builder for creators and writers.
- [hashtagforge](https://github.com/yunkuaichuang/hashtagforge) — Title + hashtag sets matched to platform, not keyword stuffing.
- [topicsieve](https://github.com/yunkuaichuang/topicsieve) — Score a pile of topic ideas down to the few worth writing.

## Hosted version

Want this inside a full creator workbench — topics, angles, drafts, and review in one flow, with your accounts, data, and history kept together? Try the hosted workbench at [yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=tldrforge).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

## 中文说明

**tldrforge（摘要归纳）**：先抽取论点、数字与限定条件再压缩，数字人名日期原样保留，逐行回源核对。

快速上手（零依赖，Python 3.9+，自带 API key）：先跑离线演示 `python3 cli.py --input examples/sample.txt --offline`，正式使用把自己的 key 放进环境变量 `TLDRFORGE_API_KEY` 再去掉 `--offline`。`--dry-run` 只打印提示词，`--format json` 输出 JSON。

想在完整创作工作台里使用——话题、角度、稿件、复盘一条流水线，账号、数据与历史统一管理——可访问托管版：[yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=tldrforge)。许可证：[MIT](LICENSE)。

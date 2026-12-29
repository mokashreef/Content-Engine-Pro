# Content Engine Pro

**A commercial WordPress plugin that writes, formats, SEO-optimizes and
schedules articles inside WordPress — using your own AI API keys.**

> This repository hosts public product documentation and issue tracking only.
> The plugin itself is proprietary commercial software distributed exclusively
> through the official store:
> **https://code-elta6ur.net/shop/content-engine-pro**

## What it does

- **Bring your own keys** — OpenAI and Claude (Anthropic) direct, plus free
  providers on the Free plan. No middleman, no per-article commission.
- **Long-form generation** — articles up to 6,000 words on paid plans, built
  section by section with checkpointing so interrupted jobs resume.
- **Gutenberg-native output** — clean heading/paragraph/list/code/table blocks,
  H2/H3 structure, featured images, internal linking.
- **SEO built in** — titles, meta descriptions, focus keywords, FAQ schema
  (JSON-LD), and integration with Yoast, Rank Math, AIOSEO and ThinkRank (Pro+).
- **Scheduling queue** — drip-feed publishing, topic bank, content series and
  courses; bulk CSV/XLSX import up to 500 rows and signed webhooks (Agency).
- **Arabic-first RTL admin** with English support, and in-WordPress updates.

## Plans (one-time, lifetime)

| Plan | Price | Sites | Highlights |
| --- | ---: | ---: | --- |
| Free | $0 | 1 | 6 articles/month, up to 700 words, free providers |
| Starter | $29 | 1 | Unlimited articles to 6,000 words, OpenAI direct, featured images |
| Pro | $59 | 5 | + Claude direct, SEO-plugin integrations |
| Agency | $119 | Unlimited | + bulk import, webhooks, white-label |

Current version: **v3.0.0**. Requirements and full feature documentation are in
[`docs/`](docs/) and on the product page.

## Tech stack

PHP 8.1+ / WordPress 6.0+, Gutenberg block assembly, queue + WP-Cron
scheduling, multi-provider AI adapters with rate-limit failover.

## Author & support

Built by **mohammad abu kashreef**, founder of Code Elta6ur
(https://mohammad.code-elta6ur.com/). Support: support@code-elta6ur.net

## License

Proprietary / commercial — see [LICENSE](LICENSE) and
[PROPRIETARY-NOTICE.md](PROPRIETARY-NOTICE.md). Not open source; do not
redistribute the plugin archive or license keys.

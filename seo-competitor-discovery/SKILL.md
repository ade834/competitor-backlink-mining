---
name: seo-competitor-discovery
description: Find and rank real Google SEO competitors for a product or website using repeat appearances and organic positions across intent-balanced keyword groups. Use when the user needs the top SEO competitors before keyword gaps, difficulty analysis or backlink mining.
---

# SEO competitor discovery

## Scope and stage gate
Identify who actually competes for target searches, not merely similar apps or high-authority domains. End with a ranked product-site shortlist (normally 5), separate SERP obstacles and tool/content benchmarks, full raw results, and a visual HTML report. Do not start backlink mining, gap/KD filtering, page redesign, purchases or outreach unless asked after the shortlist.

## Workflow
1. Confirm the website, product, conversion goal, target country/language and device. Reuse established project context and verified same-market keyword research. For cold-start websites, start from actual user needs and approved sources (e.g. Google suggestions or Ahrefs/Semrush keyword ideas); record the source of every seed. Do not assume a competitor's brand names are the primary starting queries.
2. Build representative query families, distinguishing explicit product/software searches, specified functionality, alternative/comparison searches, and problem/educational intent. Prioritize download/purchase and applicable digital functionality when conversion is the objective. Keep unrelated template, printable, publisher or learning intents as independent reference profiles; optional secondary keyword groups must not distort the primary product ranking. For similar variants, average their scores within a group rather than treating each variant as an independent market. State all weights before computing; preserve user-defined weights. 
3. Collect actual Google organic results: 20 independent main-result URLs per query by default. Prefer a trusted Google SERP provider or the live browser; a generic search API result list is not proof of exact Google order. Exclude ads, AI Overview, People Also Ask, map/image packs, sitelinks and embedded modules, but preserve genuine organic results from platforms. Record market parameters, displayed location, device, date/time, exact query, organic rank, title, original URL, host, normalized domain and evidence/screenshot reference. Follow pagination until 20 distinct URLs; do not invent missing results. Keep tool snapshots separate from live Google. Reuse prompt-relevant recent evidence with its original acquisition time if unchanged; disclose which queries were rerun. Never claim a country-level parameter proves a user's physical location.
4. Classify candidates based on the actual page/product, documenting uncertainties: direct product, related/substitute, tools/templates, editorial, platform/store, community, resource, irrelevant. Keep all rows in the raw inventory. Usually merge www and ordinary subdomains; retain original host, and document deliberate exceptions such as a distinct product subdomain or App Store/Google Play. Count a domain at most once per query at its best position; do not delete extra result URLs from evidence. A product-domain shortlist excludes stores, forums, media-only sites and unrelated results.
5. Score deterministically with [scripts/score.py](scripts/score.py). Rank tiers: 1–3 = 5, 4–10 = 3, 11–20 = 1, absent = 0. Each intent family earns its mean points divided by 5; combine using declared group weights and normalize to 100. Example conversion-focused profile: product search 40%, App comparison 40%, current digital function 20%; choose a different profile if product/goal requires it. Rank by score, same weighted linear rank score (21−rank), appearances, best position, domain. Report frequency, top 3, top 10, and per-keyword positions independently. Compare a download-only profile and a broad all-query profile when one intent may skew the list; disclose if the shortlist changes. Scores are sample visibility, not Google's ranking signals, traffic, conversion rates or market share.
6. Output (a) all-site SERP leaders and obstacles, (b) top genuine product competitors with explanation and links, (c) tool/content benchmarks separately. Flag lower-visibility strong niche performers as possible research candidates only, not proof that they are easy to outrank. Provide the raw table and screenshot index, including any incomplete evidence, and original URLs. Never claim complete coverage for incomplete or blocked queries. Ask the user to approve the final shortlist before transferring it to downstream backlink or keyword-gap analysis. Use the existing competitor-backlink-mining skill only when the user asks for that stage.

## Script data contract
Use UTF-8 JSON with `rows` objects containing `keyword`, `rank` (1 to 20), `domain`, `url`, and optional original evidence fields; `profiles` maps profile name to arrays of `{"name":"group","queries":["query"],"weight":40}`. Every included query must have ranks 1–20 exactly once. Preserve incomplete evidence separately; do not fill absent results or score them as zero. Run:
```bash
python3 scripts/score.py input.json result.json
```
The script returns profile scores and ranks; classification and scope selection must be independently documented. It performs no network activity.

## Report contract
Default to an embedded HTML-style visual report if supported, plus a self-contained saved HTML report if the user needs it. Front-load the verdict and product shortlist; use a ranked bar plot, rank heatmap by keyword, separate type/intent views, and drill-down to all 20 raw results with URL, source, market, and evidence references. Include method, data completeness, dated provenance, limitations, and old/new comparison if rerunning. No invented KPIs, unlabeled sample weights, or screenshots presented as fresh when reused. Make the report portable without external JS libraries or network access.

## Sources and boundaries
Method synthesis (not wholesale copying or installation of upstream code):
- Rampstack SEO Competitor: repeated SERP appearances and audience relevance — https://github.com/rampstackco/claude-skills/blob/main/skills/seo-competitor/SKILL.md
- OpenSEO Competitive Landscape: recurring domains and classifications — https://github.com/every-app/open-seo/blob/main/.agents/skills/competitive-landscape/SKILL.md
- SEO Superpower Pre-launch: seed discovery and intent grouping — https://github.com/benskamps/seo-superpower/blob/main/skills/researching-keywords-pre-launch/SKILL.md
- SE Ranking Competitor Gap: stage gate and reproducible evidence — https://github.com/seranking/seo-skills/blob/main/skills/seo-competitor-gap-analysis/SKILL.md

The rank-tier score and configurable intent weights are this skill's explicit heuristic, not an industry standard or external provider metric.

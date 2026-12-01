# Version 13 quality assurance

## Passed

- Build: 178 HTML pages, 124 articles (59 practical guides and 65 lessons), 18 module pages, 105 glossary entries.
- All 121 prior article filenames preserved.
- Static link/asset checks and duplicate HTML IDs, RSS and sitemap XML parsing; JavaScript syntax checks.
- Chromium rendering with stylesheet and JS inlined from generated assets: topic chip selection, native GET form configuration, simulated empty/family meals/vacation/unknown/RAG URL queries, relevant result links.
- 18 dashboard cards; module lesson list, review-question reveal, glossary filtering, current-lesson sidebar.
- Five new interactive demonstrations: conversation stepping; neuron weighted sum 0.700 and sigmoid 0.668; one training step weight 3.800 and loss 0.360; toggling pixels; retrieval no-evidence fallback.
- Desktop 1440px and mobile/tablet 390/768px overflow checks on selected pages; dropdown and mobile menu controls.

## Limitations

The environment blocks direct browser navigation (ERR_BLOCKED_BY_ADMINISTRATOR), including file URLs. Rendered-page tests use page.set_content and inlined assets; they do not verify real navigation, clipboard access or cross-page storage persistence. The browser test for actual navigation is provided to run independently on a permitted browser. The existing 17 tools and ten Lab demos were retained but not fully regression-tested here. Live GitHub Pages deployment, Cloudflare analytics, external links and comprehensive accessibility and performance audits were not performed. Some lessons and many guides remain short; further subject-specific editorial review is needed. No mandatory paid APIs or hosting are required under normal GitHub Pages free-plan usage.

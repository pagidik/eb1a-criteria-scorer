# ⚖️ EB-1A Criteria Auto-Scorer

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Live Demo](https://img.shields.io/badge/demo-live-brightgreen)](https://eb1a-criteria-scorer.vercel.app)
[![No Backend](https://img.shields.io/badge/backend-none-lightgrey)](https://github.com/pagidik/eb1a-criteria-scorer)

**Paste your CV — get instant AI scoring across all 10 USCIS EB-1A extraordinary ability criteria.**

→ **[Live Demo](https://eb1a-criteria-scorer.vercel.app)**

---

## What it does

The EB-1A green card requires demonstrating "extraordinary ability" by meeting **at least 3 of 10 USCIS criteria**. But figuring out which criteria you meet — and how strong each one is — usually costs thousands in attorney fees.

This tool gives you a free, instant answer:

- 📊 **Scores all 10 criteria** (0–10) based on your CV text
- ✅ **Lists specific evidence** found in your background for each criterion
- 🔴 **Highlights gaps** and what to do to strengthen each area
- 🎯 **Top 3 action items** to build the strongest possible case
- ⚡ **Verdict** on whether you're likely ready to file

All powered by Claude (Anthropic), running entirely in your browser. No backend, no data stored, no accounts.

---

## Who it's for

- Researchers, engineers, scientists, and artists exploring EB-1A eligibility
- H-1B / F-1 OPT holders who want to understand their self-petition options
- Anyone preparing to work with an immigration attorney (come in knowing your case)

---

## How to use

1. **Open the live demo:** [eb1a-criteria-scorer.vercel.app](https://eb1a-criteria-scorer.vercel.app)
2. **Add your Anthropic API key** — get one free at [console.anthropic.com/keys](https://console.anthropic.com/keys)
3. **Paste your full CV/resume** (plain text)
4. Hit **Score My CV** — results in ~20 seconds

Your API key is saved in `localStorage` and never leaves your browser.

---

## The 10 EB-1A Criteria

| # | Criterion | Example Evidence |
|---|-----------|-----------------|
| 1 | Awards & Prizes | National competitions, fellowships, grants from prestigious orgs |
| 2 | Selective Memberships | IEEE Senior/Fellow, ACM Fellow, National Academy |
| 3 | Published Media Coverage | Press articles *about you* in major media |
| 4 | Judging Others' Work | Peer reviewer, grant panels, PhD committees |
| 5 | Original Contributions | Patents, algorithms, methods widely adopted |
| 6 | Scholarly Articles | Peer-reviewed papers, conference proceedings |
| 7 | Artistic Exhibitions | Keynotes at major conferences, artistic showcases |
| 8 | Critical / Leading Role | Director, VP, tech lead at a distinguished org |
| 9 | High Salary | Top 10–15% compensation for your field |
| 10 | Commercial Success | Revenue, product users, business metrics |

---

## Tech stack

- **Pure static HTML** — single `index.html`, zero dependencies
- **Claude claude-opus-4-5** (via direct browser API call)
- **Vercel** for hosting

No build step. No npm. No backend.

---

## Run locally

```bash
git clone https://github.com/pagidik/eb1a-criteria-scorer
cd eb1a-criteria-scorer
# Open index.html in your browser
open index.html
```

That's it. Works offline too (except for the AI scoring call).

---

## Self-deploy

```bash
npx vercel --yes
```

Or fork and connect to Vercel for automatic deploys on push.

---

## ⚠️ Disclaimer

This tool is **not legal advice**. Scores are AI-generated assessments, not attorney opinions. Always consult a qualified immigration attorney before filing an EB-1A petition. USCIS adjudicates cases holistically — a "passing score" here does not guarantee approval.

---

## Contributing

PRs welcome. Some ideas:
- Add export to PDF
- Add a "practice mode" with sample CVs from different fields
- Support for non-English CVs (translate then score)
- Criterion-specific guidance pages

---

## License

MIT © 2026 [Kishore Reddy Pagidi](https://linkedin.com/in/kishore005)

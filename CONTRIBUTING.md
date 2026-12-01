# Contributing to microsaas-hub

We welcome community contributions to **`microsaas-hub`**! This repository is built on substance, deterministic checks, and the **Open Agent Skills Standard**.

---

## The 5 Pillars of the Open Agent Skills Standard

All skills and contributions must satisfy these 5 core requirements:

1. **Valid YAML Frontmatter (`SKILL.md`):**
   - Must include `name` (lowercase kebab-case) and `description` (>= 20 characters, specific triggers and scope).
   - Must include `metadata.author` and `metadata.tags`.

2. **Strict Line Limit (< 500 lines):**
   - Keep `SKILL.md` concise (target: 120–250 lines) for fast discovery and low token overhead.
   - Move detailed rubrics, checklists, and templates into `references/*.md` for progressive disclosure on demand.

3. **Deterministic Verification Scripts (`scripts/`):**
   - Every skill must include at least one automated helper or validation script.
   - Scripts **must strictly rely on Python 3 standard library** (zero external pip dependencies) to ensure immediate execution in any environment.
   - Deterministic exit codes:
     - `0`: Clean / PASS
     - `1`: Validation findings / smells detected
     - `2`: CLI usage / path error

4. **Zero-Hype Copy Policy:**
   - No marketing buzzwords (`revolutionary`, `game-changer`, `10x`, `supercharge`, `mind-blowing`, `magic`, etc.).
   - No star-begging phrases ("please star", "help us reach 1,000 stars", etc.).
   - Document concrete failure modes, measurable before/after metrics, and honest limitations.

5. **60-Second Install Contract:**
   - Document single-command copy-paste installation for major harnesses: Google Antigravity, Claude Code, Gemini CLI, Cursor, Windsurf, and Codex.

---

## Development Workflow

### 1. Prerequisites
- Python 3.9+ (no `pip install` required)
- Git 2.20+

### 2. Local Verification Gate
Before submitting any pull request or commit, run the repository verification tools:

```bash
# On POSIX (Linux / macOS):
python3 scripts/verify_microsaas_hub.py --verify-all
python3 -m unittest discover -s tests

# On Windows:
py scripts\verify_microsaas_hub.py --verify-all
py -m unittest discover -s tests
```

Ensure all verification checks exit with code `0`.

### 3. Repository Structure Conventions
```text
microsaas-hub/
├── SKILL.md              # Master orchestrator instructions (<500 lines)
├── scripts/              # Zero-dependency Python 3 stdlib tools
│   ├── evaluate_system.py
│   └── verify_microsaas_hub.py
├── references/           # Architecture & state specifications
│   ├── venture_architecture.md
│   └── decision_replay_protocol.md
├── skills/               # Modular companion skills
│   ├── microsaas-discovery/
│   ├── microsaas-research/
│   ├── microsaas-validation/
│   ├── microsaas-product/
│   ├── microsaas-distribution/
│   └── microsaas-metrics/
├── tests/                # Standard Python test suite
├── .agents/              # Repo context contract
├── CONTRIBUTING.md       # Contribution guidelines
└── README.md             # Value proposition, visual proof, 1-line install
```

### 4. Git Commit Guidelines
Follow the Conventional Commits specification:
- `feat:` New capability or evaluation dimension
- `fix:` Bug fix in scripts, templates, or instructions
- `docs:` Documentation improvements or reference guides
- `chore:` Maintenance, repository hygiene, or packaging updates
- `refactor:` Code restructuring without behavioral change

### 5. Pull Request Checklist
- [ ] `SKILL.md` has valid frontmatter and is under 500 lines.
- [ ] Helper scripts run on Python stdlib with zero external dependencies.
- [ ] `python3 scripts/verify_microsaas_hub.py --verify-all` passes locally with exit code `0`.
- [ ] Unit tests pass via `python3 -m unittest discover -s tests`.
- [ ] No marketing buzzwords or star-begging added.
- [ ] Documentation updated to reflect changes.

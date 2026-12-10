# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a **Jekyll-based educational content site** for Class 11 Physics, Chemistry, and Mathematics (PCM) study materials. The site uses the `just-the-docs` theme and is deployed to GitHub Pages at `https://rajdeepd.github.io/pcm_content_adv_2`.

**Key characteristics:**
- **Static site generator**: Jekyll 4.4.1
- **Theme**: just-the-docs (with extensive custom CSS)
- **Base URL**: `/pcm_content_adv_2` (configured in `_config.yml`)
- **Target audience**: Class 11 students preparing for JEE and CBSE exams

## Jekyll Commands

```bash
# Install dependencies
bundle install

# Serve locally (accessible at http://127.0.0.1:4000/pcm_content_adv_2/)
bundle exec jekyll serve

# Build static site (output to _site/)
bundle exec jekyll build

# Clean generated files
bundle exec jekyll clean
```

## Content Structure

Content is organized hierarchically: **Class → Source → Subject → Topic**

```
class11/
├── ncert/          # Official CBSE textbooks
├── cengage/        # Detailed theory with solved examples  
├── arihant/        # JEE-oriented notes (e.g., Algebra §2.8)
└── modulus/        # Primary content source: concept sheets, problem sets, test analysis
    ├── physics/
    │   ├── bridge-course/      # Introductory topics (kinematics, calculus, locus)
    │   ├── hcverma/           # HC Verma textbook chapter notes
    │   └── tuition/           # Homework and solutions
    ├── chemistry/
    │   ├── bridge-course/      # Mole concept, stoichiometry (days 1-15)
    │   ├── awasthi/           # Practice problems
    │   └── tution-notes/      # Scanned tuition notes (pages 1-20)
    ├── maths/
    │   ├── bridge-course/      # Sets, logarithms, progressions, matrices
    │   └── fiitjee/           # FIITJEE material
    └── test-analysis/          # Test performance tracking (30 Mar, 18 Apr)
```

## Navigation Hierarchy

Pages use Jekyll front matter with `nav_order`, `parent`, and `grand_parent` to build the site navigation tree:

```yaml
---
layout: default
title: Page Title
nav_order: 1
parent: Parent Page Title
grand_parent: Grandparent Page Title  
description: "Brief description"
mathjax: true                        # Enable if page uses math
has_children: true                    # For hub/index pages
---
```

**Navigation follows file hierarchy** - the `parent` must match the `title` of the parent page's front matter exactly.

## Content Organization Patterns

### Bridge Course Pattern
Topics organized as: `0-theory.md` → `1-level1.md` → `2-level2.md` → `3-level3.md`
- Theory files contain definitions, formulas, and conceptual explanations
- Level files contain graded problem sets (Level 1 = basic, Level 4 = Olympiad)

### Day-Based Pattern (Chemistry)
Sequential lessons: `day1.md`, `day2.md`, ... or `day8/0-theory.md`, `day8/1-questions.md`

### Chapter Pattern (HC Verma)
`ch3-kinematics/3.1-rest-and-motion.html`, `ch3-kinematics/3.2-distance-displacement.html`

### Scan Pages
Full textbook page scans stored in `pages/` subfolder (e.g., `5-locus/pages/locus-theory-1.png`)
- Referenced from main content with dedicated `scan-page-*.md` files
- Figures extracted as individual PNG/SVG files in `images/` subfolder

## Images and Figures

**Storage locations:**
- **Extracted figures**: `images/figure1-name.svg` or `images/figure1-name.png`
- **Full page scans**: `pages/page-name.png`
- **Raw scans**: `raw-images/` (if needed)

**Image references in markdown:**
```markdown
![Alt text](/pcm_content_adv_2/path/to/image.png){: style="width:280px;display:block;margin:1rem auto;"}
```

**Important**: Always use absolute paths from site root (`/pcm_content_adv_2/...`), not relative paths or Jekyll's `relative_url` filter for images.

## Custom Styling

The site uses extensive custom CSS defined in `_includes/head_custom.html`. Key style classes:

**Content boxes:**
- `.info-card` - Blue-bordered info boxes
- `.key-points` - Green-bordered key takeaways
- `.formula-box` - Yellow-bordered formula highlights
- `.definition` - Purple-bordered definitions
- `.example` - Teal-bordered examples
- `.warning` - Amber-bordered warnings

**Notebook style (for scanned notes):**
- `.notebook-manuscript-heading` - Red headings (mimicking ink)
- `.notebook-yellow-box` - Yellow highlighted formulas
- `.manuscript-strip` - Colored content strips (blue/teal variants)
- `.ms-label-*` - Colored inline labels (blue/teal/violet/red)

**Badges and tags:**
- `.badge-ncert`, `.badge-cengage`, `.badge-arihant`, `.badge-modulus` - Source badges
- `.tag-easy`, `.tag-medium`, `.tag-hard` - Difficulty indicators

**Subject banners:**
- `.section-physics`, `.section-chemistry`, `.section-maths` - Top border colors

## MathJax Support

Mathematical notation enabled with `mathjax: true` in front matter. Uses MathJax 3 CDN loaded via `_includes/mathjax.html`.

**Inline math**: `$equation$` or `\(equation\)` 
**Display math**: `$$equation$$` or `\[equation\]`

**Kramdown + `markdown="1"` divs**: Never use raw `|` for magnitude in math — use `\lvert...\rvert` (pipes trigger table parsing). See `.cursor/rules/phyph1ex-typed-latex.mdc` for Phys Ph-1 ex-book typed pages.

**Set braces**: Never write `\{ \}` for set braces. Kramdown consumes the backslash and emits a bare `{`, which MathJax then reads as a grouping delimiter, so the braces render as *nothing at all* — `$\{0,1,4\}$` silently becomes `0, 1, 4`. Use `\lbrace` and `\rbrace` instead.

## Mermaid Diagrams

Concept graphs use Mermaid.js (loaded in `head_custom.html`):

````markdown
```mermaid
graph TD
    A[Concept A] --> B[Concept B]
```
````

JavaScript automatically converts `code.language-mermaid` blocks to rendered diagrams.

## File Naming Conventions

- **Theory files**: `0-theory.md` or descriptive names (`1-introduction.md`)
- **Problem sets**: `1-level1.md`, `2-level2.md`, etc.
- **Day files**: `day1.md`, `day2.md` or `day8/0-theory.md`
- **Images**: `figure1-descriptive-name.png/svg`
- **Scans**: `scan-page-1.md`, `locus-theory-1.png`

## Common Content Patterns

### Linking Between Pages
```markdown
[Link text]({{ '/path/to/page/' | relative_url }})
```

### Problem Structure
```markdown
**Q1.** Problem statement here.

<details>
<summary>Solution</summary>
Solution content...
</details>
```

### Adding New Topic

1. Create folder under appropriate path (e.g., `class11/modulus/physics/bridge-course/new-topic/`)
2. Add `index.md` with navigation front matter
3. Add theory file (`0-theory.md`) and problem sets
4. Ensure `parent` values match exactly with parent page titles
5. Test locally with `bundle exec jekyll serve`

## Test Analysis Pattern

Located in `class11/modulus/test-analysis/[date]/`:
- `analysis.html` - Score report
- `answer-key.html` - Correct answers
- `weak-points-analysis.html` - Concept gaps
- Subject-specific files: `physics/questions.html`, `chem/solutions.html`

## Important Notes

- **Dropbox placeholders**: Some users have Dropbox-synced files that appear in `ls` but aren't locally available. Use Read tool to verify file accessibility before operations.
- **Exclude archive**: `class11/modulus-archive` is excluded from Jekyll build (see `_config.yml`)
- **Base URL required**: All absolute paths must include `/pcm_content_adv_2` prefix
- **MathJax must be enabled**: Set `mathjax: true` in front matter for pages with equations
- **Navigation order**: `nav_order` determines sidebar position (lower numbers appear first)

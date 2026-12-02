<a href="https://lsma.co.uk/courses"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/lsma-walk-courses.svg" alt="LSMA, London School of Multiomics and AI: learn by doing, on real data" width="100%"></a>

# Independent project: Introduction to R

LSMA · Introduction to R · Independent project

<p>
<img src="https://img.shields.io/badge/LSMA-independent%20project-D9481F?style=flat-square" alt="LSMA independent project">
<img src="https://img.shields.io/badge/course-Introduction%20to%20R-0F1B33?style=flat-square" alt="Course">
<img src="https://img.shields.io/badge/language-R-276DC3?style=flat-square&logo=r&logoColor=white" alt="Language">
<img src="https://img.shields.io/badge/checks-automatic-2F7D5B?style=flat-square&logo=githubactions&logoColor=white" alt="Automatic checks">
</p>

## What this is

This is the final lesson of Introduction to R, and the last step to finishing the course and
earning your certificate. In the four module projects we gave you the question, the data and the
checkpoints. Here you choose. You ask your own question, find public or synthetic data to answer
it, analyse it in R, make honest figures and write a short report, as you would in a real lab.

Everything you need has already appeared in the course: R basics (Module 1), statistics
(Module 2), figures that tell the truth (Module 3) and RNA-seq analysis with DESeq2 (Module 4).
The project is your chance to put them together without a recipe.

Allow 8 to 15 hours, spread over a week or two.

## The three routes

Pick one. All three count the same. Full details, datasets and pitfalls are in
[ROUTES.md](ROUTES.md).

| Route | What you do | Good for |
|---|---|---|
| **A · Guided start** | Return to the airway experiment from Module 4 and ask a new question: how much does the result depend on the choices you make (the design formula, the cut-offs, shrinkage)? | A first open project, with a clear path from the Module 4 code |
| **B · A curated public dataset** | Choose one of five openly licensed datasets we have checked (RNA-seq, health survey or ecology data) and ask your own question of it | Applying the course to data you have not seen before |
| **C · Your own question** | Bring your own question and find public or synthetic data to answer it | Students with a question from their work or studies |

Whichever route you choose, use only public or synthetic data. Never use data about real patients
or any other identifiable person, even if you have access to it at work.

## What you hand in

| File or folder | What it holds |
|---|---|
| `plan.md` | your one-page plan, filled in **before** you start the analysis |
| `data/README.md` | every data source: name, link, licence, date accessed, any processing |
| `scripts/` | your R scripts, numbered in the order they run |
| `figures/` | at least three figures, each used in the report |
| `results/` | tables your scripts write |
| `report.md` | your report, 1,500 to 2,500 words, under fixed headings |
| `CHECKLIST.md` | the final checklist, every box ticked |

[RUBRIC.md](RUBRIC.md) describes what good work looks like under each heading. Use it to review
your own work before you share it.

## Before you start

1. Get your own copy of this repository. Use the GitHub Classroom invitation link in the
   independent project lesson on lsma.co.uk, or click **Use this template** on GitHub. Your copy
   is private.
2. Clone your copy to your computer and open the folder in RStudio as a Project
   (File > New Project > Existing Directory), as in Module 1, lesson 1.
3. Read [ROUTES.md](ROUTES.md) and choose a route.

## Steps

### 1. Plan

Fill in `plan.md`: your route, your question, why it matters, the data, the methods, the figures
you expect and what could go wrong. Keep it to one page. Commit it before you start the analysis,
so you can see later how your plan changed. That record is part of honest work.

### 2. Data

Get your data and record it in `data/README.md`. Small files (a few MB) can go in `data/`. Larger
files should be fetched by a script: write `scripts/01_data.R` so it downloads the data into
`data/downloaded/`, which is never committed. Files over 50 MB must not be committed at all. Treat
`data/` as read-only, as in Module 2, lesson 8.

### 3. Analysis

Work in the numbered scripts in `scripts/`: `01_data.R`, `02_analysis.R`, `03_figures.R`. Each has
a TODO outline. Add more scripts if you need them, and keep the numbers in the order they run.
Write tables to `results/` and figures to `figures/` from the scripts, never by hand.

### 4. Report

Write `report.md` under the headings already there. If you prefer Quarto (Module 2, lesson 8),
write `report.qmd` instead and render it to Markdown with `quarto render report.qmd --to gfm`, so
that `report.md` exists for the check. Refer to each figure by its path, for example
`![Volcano plot](figures/volcano.png)`.

In the **Reproducibility** section, give the one-line command that reruns everything, for example
`Rscript scripts/01_data.R && Rscript scripts/02_analysis.R && Rscript scripts/03_figures.R`.

### 5. Share

Tick every box in `CHECKLIST.md`, commit and push. Restart R and rerun your scripts from the top
once more before you do: if they rebuild every table and figure without help, your work is
reproducible.

## How the check works

Every time you push, the **Checks** tab (GitHub Actions) runs `tests/check_results.py`. It does not
run R and does not judge your science. It checks that the project is complete:

- `plan.md` names a route (A, B or C) and every heading is filled in;
- `report.md` has every heading, filled in; 1,500 to 2,500 words, not counting the References or
  code blocks; an AI use section; at least three references or data citations;
- `figures/` holds at least three image files (PNG, SVG, PDF or JPG), each over 5 KB, and each
  referenced in `report.md`;
- at least one script has changed from the starter, and the report gives a one-line run command;
- `data/README.md` records at least one source with a link and a licence, and no data file over
  50 MB is committed;
- no passwords, API keys or tokens, and no personal-data columns (such as name, email, address,
  postcode, date of birth, NHS number or phone) in CSV files;
- every box in `CHECKLIST.md` is ticked.

A green tick means the project is complete. You can run the same check on your own computer first:
`python tests/check_results.py`. You can push as often as you like.

### If a check fails

Open the **Actions** tab, click the latest run and read the log. Each line names one item and says
what to look at, for example:

```
FAIL  Report · length: report.md has 1,214 words (not counting References or code); aim for 1,500 to 2,500
```

Fix that item, commit and push again.

## Sharing your project

Keep your repository private while you work. When you have finished, you may make it public as a
portfolio piece: on GitHub, open **Settings**, then **Change repository visibility**. Before you
do, check once more that it holds no personal data, no passwords or keys, and only data you are
allowed to share under its licence. A clear, honest, reproducible project is a good thing to show
an employer or a supervisor.

## Getting help

- The independent project lesson on lsma.co.uk, and the lessons named in ROUTES.md.
- Helix, the course tutor.
- Email info@lsma.co.uk.

Never post personal data in a public place, including issues and discussions on GitHub.

**Follow LSMA**

<p>
  <a href="https://lsma.co.uk"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-website.svg" alt="LSMA: lsma.co.uk" height="54"></a>
  <a href="https://www.linkedin.com/showcase/113252126/"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-linkedin.svg" alt="LSMA on LinkedIn" height="54"></a>
  <a href="https://www.instagram.com/lsma.uk/"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-instagram.svg" alt="LSMA on Instagram: @lsma.uk" height="54"></a>
  <a href="mailto:info@lsma.co.uk"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-email.svg" alt="Email: info@lsma.co.uk" height="54"></a>
</p>

Good luck, and enjoy the project.

**Dr. Anas Alzaeem**<br>
Academic Director, LSMA

[![Dr. Anas Alzaeem, Academic Director, LSMA](https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/signature/LSMA_Banner_Anas_Alzaeem.png)](https://lsma.co.uk)

© 2026 MultiOmics Intelligence Ltd. LSMA is the education arm of MultiOmics Intelligence. Code licensed under MIT.

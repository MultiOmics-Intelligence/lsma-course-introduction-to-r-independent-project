# The three routes

Choose one route and write it in `plan.md`. All three count the same toward finishing the course.
Whichever you choose, the deliverables are the same in shape: a plan, documented data, numbered
scripts, at least three honest figures and a report of 1,500 to 2,500 words.

The lessons named below are the ones to reopen. In this course:

- **Module 1 · R basics:** lesson 1 Setting up R and RStudio, lesson 2 Vectors, functions and
  loops, lesson 3 Data frames and files, lesson 4 Cleaning data with dplyr and tidyr, lesson 5
  Figures with ggplot2.
- **Module 2 · Statistics:** lesson 1 Describing data, lesson 2 Comparing two groups, lesson 3
  Counts and proportions, lesson 4 Correlation and linear regression, lesson 5 Multiple testing and
  power, lesson 6 A reproducible workflow; project: Risk factors for low birth weight.
- **Module 3 · Figures that tell the truth:** lesson 1 Choosing the right chart, lesson 2 Showing
  distributions, lesson 3 Comparisons and uncertainty, lesson 4 Colour that works for everyone,
  lesson 5 Honest axes and scales, lesson 6 Multi-panel figures, lesson 7 Omics figures, lesson 8
  Publication-ready export; project: Remake a figure.
- **Module 4 · RNA-seq analysis:** lesson 1 RNA-seq counts and exploration, lesson 2 Differential
  expression with DESeq2, lesson 3 Volcano plot and interpretation; project: Counts to results.

---

## Route A · Guided start: how much do your choices matter?

**Builds on:** Module 4, all three lessons and the Counts to results project.

In Module 4 you analysed the airway experiment: airway smooth muscle cells from four donors, each
treated with dexamethasone (a glucocorticoid) or left untreated, with the paired design
`~ cell + dex`. You followed one path through it. Real analyses involve many small choices, and a
careful scientist asks how much the answer depends on them.

**Question:** how much do the main analysis choices change which genes airway cells respond with
when treated with dexamethasone, and which findings survive every reasonable choice?

**Data:** the `airway` Bioconductor package (Himes et al., 2014, PLoS ONE 9:e99625; GEO
GSE52778), licence LGPL. You installed it in Module 4, lesson 1:
<https://bioconductor.org/packages/airway/>

**Suggested steps:**

1. Explore the data again (Module 4, lesson 1): library sizes, a variance-stabilised PCA coloured by
   treatment and shaped by donor. Which separates the samples more, donor or treatment?
2. Fit two models (Module 4, lesson 4): the unpaired `~ dex` and the paired `~ cell + dex`. Compare
   the number of genes with padj < 0.05, and plot one model's log2 fold changes against the other's.
3. Vary the cut-offs (Module 2, lesson 7, and Module 4, lesson 5): padj < 0.05 and < 0.01, with and
   without a |log2 fold change| > 1 threshold. How many genes stay on the list every time?
4. Compare unshrunk and apeglm-shrunk fold changes (Module 4, lesson 4) for low-count and
   high-count genes. Which genes move most, and why?
5. Check biology you can trust: well-known glucocorticoid response genes such as FKBP5, TSC22D3,
   PER1 and DUSP1 should rise. Plot their normalised counts per donor with `plotCounts()`
   (Module 4, lesson 5).

**What to deliver:** at least three figures, for example the PCA, the model-against-model fold
change scatter and a volcano plot of your final choice with a few genes labelled; a results table
of the genes found under every setting; and a report that says which conclusions are robust and
which depend on a choice.

**Pitfalls:**

- Comparing gene counts across models without saying which cut-off you used.
- Treating a gene that crosses padj 0.05 under one setting but not another as "found" or "lost":
  it was near the line either way.
- Forgetting that `results()` reports the last variable in the design unless you give a contrast.
- Labelling every significant gene on the volcano plot (Module 3, lesson 7). Label a handful.
- Describing four donors as if they were a population. Say what four donors can and cannot show.

---

## Route B · A curated public dataset

**Builds on:** whichever modules your question needs. RNA-seq datasets build on Module 4; the
survey and ecology datasets build on Modules 2 and 3.

Choose one of the datasets below and ask your own question of it. Each is openly licensed, free to
use for teaching, and installs from inside R, so nothing large has to be committed. Record it in
`data/README.md` with the link, the licence and the date you installed it.

| Dataset | What it is | Licence | Link |
|---|---|---|---|
| **pasilla** (Bioconductor) | RNA-seq of *Drosophila* cells with the splicing regulator *pasilla* knocked down by RNAi, against untreated cells: 7 samples, single-end and paired-end. Brooks et al., 2011, Genome Research 21:193–202; GEO GSE18508 | LGPL | <https://bioconductor.org/packages/pasilla/> |
| **fission** (Bioconductor) | RNA-seq time course of fission yeast, wild type and *atf21* mutant, after oxidative stress: 36 samples. Leong et al., 2014, Nature Communications 5:3947; GEO GSE56761 | LGPL | <https://bioconductor.org/packages/fission/> |
| **macrophage** (Bioconductor) | RNA-seq of human macrophages from six donors, made from induced pluripotent stem cells, at rest or stimulated with interferon gamma, *Salmonella* or both: 24 samples. Alasoo et al., 2018, Nature Genetics 50:424–431 | GPL (>= 2) | <https://bioconductor.org/packages/macrophage/> |
| **NHANES** (CRAN) | 10,000 participants of the US National Health and Nutrition Examination Survey 2009–2012, resampled for teaching: body measures, blood pressure, diabetes, lifestyle. No identifiers. Survey data from the US Centers for Disease Control and Prevention | GPL (>= 2) | <https://cran.r-project.org/package=NHANES> |
| **palmerpenguins** (CRAN) | Body measurements of 344 penguins of three species on three islands near Palmer Station, Antarctica. Gorman, Williams and Fraser, 2014, PLoS ONE 9:e90081 | CC0 | <https://allisonhorst.github.io/palmerpenguins/> |

Install them with `BiocManager::install("pasilla")` (and likewise `fission` or `macrophage`), or
`install.packages("NHANES")` and `install.packages("palmerpenguins")`.

**Example questions:**

- *pasilla:* which genes change when pasilla is knocked down, and does the library type
  (single-end or paired-end) need to be in the design? (`~ type + condition`, as the paired design
  in Module 4, lesson 4.)
- *fission:* do wild-type and mutant yeast respond differently to stress at one chosen time point?
  Keep to a two-group or two-factor comparison you can explain; full time-course models go beyond
  this course.
- *macrophage:* which genes respond to interferon gamma, with donor in the design? Start from the
  gene-level counts described in the package vignette.
- *NHANES:* is blood pressure associated with physical activity, and does the association hold
  after adjusting for age and BMI? (Module 2, lessons 2, 4 and 5.)
- *palmerpenguins:* do bill dimensions separate the three species, and what happens to the
  bill length–depth relation when you ignore species? (Module 2, lesson 5, and Module 3.)

**What to deliver:** at least three figures that answer your question honestly, the tables behind
them in `results/`, and a report that states the effect sizes with their uncertainty, not only
p-values.

**Methods to reuse:** cleaning and reshaping (Module 1, lesson 5); describing data and choosing a
test (Module 2, lessons 1, 2 and 4); regression with covariates (Module 2, lesson 5); multiple testing
whenever you test many things (Module 2, lesson 7); choosing the chart, showing distributions and
uncertainty, colour and axes (Module 3, lessons 1 to 5); for RNA-seq, the whole of Module 4.

**Pitfalls:**

- Asking a question the data cannot answer. NHANES is observational: it shows associations, not
  causes. Survey weights matter for national estimates; if you do not use them, say your results
  describe this sample only.
- Ignoring missing values. Count them before you start (Module 2, lesson 1) and say how you handled
  them.
- In RNA-seq, mixing up the sample order between the count matrix and the sample sheet, or leaving
  out a known source of variation (library type, donor) from the design.
- Fishing: testing many questions and reporting only the one with a small p-value. Write your main
  question in `plan.md` first, and label anything else as exploratory.
- Using a dataset's own example analysis as your project. Start from it if you like, but ask your
  own question.

---

## Route C · Your own question

**Builds on:** any module, usually several.

Bring a question from your work, your studies or your curiosity, and find public or synthetic data
to answer it. Good sources of public data include GEO (<https://www.ncbi.nlm.nih.gov/geo/>), the
Bioconductor experiment data packages, the UK Data Service open data, the Office for National
Statistics and data published with papers under an open licence. You may also simulate data, as in
Module 2, lesson 7: if you do, keep the simulation script in `scripts/` and say clearly in the
report that the data are synthetic.

**What to deliver:** the same as the other routes. Your plan should explain why the data can answer
the question, and your `data/README.md` must give the licence of every source.

**Methods to reuse:** choose from the whole course, and name in `plan.md` the lessons you will
reopen. Methods beyond the course are welcome, but explain them in plain words and say how you
checked that you used them correctly.

**Pitfalls:**

- Data you are not allowed to share. If the licence is unclear, or the data are about people who
  could be identified, do not use them. Never use patient data from your workplace, even
  anonymised.
- A question too big for 8 to 15 hours. Narrow it: one population, one outcome, one comparison.
- Large files. Download them with `scripts/01_data.R` into `data/downloaded/` (never committed)
  instead of committing them. Files over 50 MB fail the check.
- Changing the question after seeing the results without saying so. It is fine to change your
  plan; record what changed and why in the report.

# Independent project · Step 2 · Analysis
# Reads the clean data written by 01_data.R and writes result tables to results/.
# Lessons to revisit: Module 2 (statistics) and Module 4 (RNA-seq with DESeq2), as named in your plan.

dir.create("results", showWarnings = FALSE)
set.seed(1)   # fix the random numbers if any step uses them, so the results can be repeated


# ---- 1 · Read the clean data ----
# TODO: read what 01_data.R saved, for example readRDS("results/dds.rds") or
#       read.csv("results/clean_data.csv").


# ---- 2 · Describe ----
# TODO: summarise the data for your question (Module 2, lesson 1): group sizes, means or medians
#       with spread, library sizes for RNA-seq (Module 4, lesson 1).
# TODO: save the summary table to results/.


# ---- 3 · Test or model ----
# TODO: run the main analysis from your plan, for example:
#       a comparison of two groups or a regression with covariates (Module 2, lessons 2 to 4), or
#       DESeq() with your design formula, results() and lfcShrink() (Module 4, lesson 2).
# TODO: if you test many things, adjust for multiple testing (Module 2, lesson 5); DESeq2's padj
#       already does this. Remove NA values explicitly before you apply a cut-off.
# TODO: report each effect with its size and its 95% confidence interval, then the p-value.
# TODO: save the full results table to results/, for example
#       write.csv(data.frame(gene = rownames(res), as.data.frame(res)), "results/deseq2_results.csv", row.names = FALSE)


# ---- 4 · Check that the answer does not hang on one choice ----
# TODO: rerun the main step with one reasonable alternative (another cut-off, design or test) and
#       save how the answer changes. Write down which conclusions survive.


# ---- 5 · Record versions ----
# TODO: save the R and package versions for the Reproducibility section, for example
#       writeLines(capture.output(sessionInfo()), "results/session_info.txt")

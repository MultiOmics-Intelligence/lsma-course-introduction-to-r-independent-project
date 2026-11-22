# Independent project · Step 3 · Figures
# Reads the tables written by 02_analysis.R and saves every figure to figures/.
# Make at least three figures, each answering one question, and use each one in report.md.
# Lessons to revisit: Module 1, lesson 5; Module 3, all lessons; Module 4, lesson 3.

library(ggplot2)
dir.create("figures", showWarnings = FALSE)

# Colour that works for everyone (Module 3, lesson 4): the Okabe-Ito palette
okabe <- c("#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7", "#000000")


# ---- Figure 1 · The data ----
# TODO: show the data before any test: distributions (Module 3, lesson 2), or a PCA of
#       variance-stabilised counts for RNA-seq (vst() and plotPCA(), Module 4, lesson 1).
# TODO: save it with ggsave("figures/<name>.png", width = 6, height = 4, dpi = 300).


# ---- Figure 2 · The main result ----
# TODO: show your answer with its uncertainty (Module 3, lesson 3): estimates with 95% intervals,
#       or a volcano plot with a handful of labelled genes (Module 3, lesson 7, and Module 4, lesson 3).
# TODO: check honest axes and scales (Module 3, lesson 5) and readable labels with units.


# ---- Figure 3 · A check or a closer look ----
# TODO: show how robust the answer is, or a closer look at a few results, for example counts per
#       sample for chosen genes (plotCounts(), Module 4, lesson 3) or a comparison of two analysis choices.
# TODO: if you combine panels, use patchwork and label them a, b, c (Module 3, lesson 6).
# TODO: export at publication quality (Module 3, lesson 8): PNG at 300 dpi, or PDF/SVG.

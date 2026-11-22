# Independent project · Step 1 · Get and check the data
# Run from the project folder (open it as an RStudio Project), so that "data/..." points to the
# right place. This script reads or downloads the raw data and checks it. It never edits files in
# data/ by hand: anything it changes is written to results/.
# Lessons to revisit: Module 1, lessons 3 and 4; Module 2, lessons 1 and 6.

dir.create("results", showWarnings = FALSE)
dir.create("data/downloaded", showWarnings = FALSE, recursive = TRUE)


# ---- 1 · Get the data ----
# TODO: load your data. Choose the line that fits your route, for example:
#       Route A:  library(airway); data(airway)
#       Route B:  a Bioconductor or CRAN data package (see ROUTES.md), or read a small file in data/
#       Route C:  download a public file into data/downloaded/ with download.file(), so that large
#                 files are fetched by this script and never committed
# TODO: record the source, link, licence and today's date in data/README.md.


# ---- 2 · Look before you analyse ----
# TODO: check the size (dim()), the column types (str()) and the first rows (head()).
# TODO: count the missing values in each column (colSums(is.na(...))) and decide how to handle them.
# TODO: for RNA-seq, check that the sample sheet's row order matches the count columns
#       (stopifnot(all(colnames(counts) == rownames(samples)))).
# TODO: check no column holds personal data (names, contact details, dates of birth, ID numbers).


# ---- 3 · Clean and save ----
# TODO: make the changes your plan needs (filter, select, recode factors with the right reference
#       level, as in Module 1, lesson 4) and save the clean data to results/, for example
#       write.csv(clean, "results/clean_data.csv", row.names = FALSE)
#       or, for a DESeq2 object, saveRDS(dds, "results/dds.rds")

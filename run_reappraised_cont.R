.libPaths(c(path.expand("~/R/libs"), .libPaths()))
suppressPackageStartupMessages(library(reappraised))
ev <- "evidence"
cont <- read.csv(file.path(ev, "reappraised_cont.csv"), stringsAsFactors = FALSE)
pc <- load_clean(import = "no", file.cont = "cont", pval_cont = "yes",
                 format.cont = "wide", verbose = FALSE)$pval_cont_data
res <- pval_cont_fn(pc, calc_refp = "y", seed = 1, sims = 200, btsp = 50, verbose = FALSE)
saveRDS(res, file.path(ev, "reappraised_pval_cont_result.rds"))
cat("names(res):", paste(names(res), collapse = ", "), "\n")
cat("names(res$all_results):", paste(names(res$all_results), collapse = ", "), "\n")
ar <- res$all_results
for (n in names(ar)) {
  x <- ar[[n]]
  if (is.numeric(x) && length(x) <= 3) cat("  ", n, "=", paste(x, collapse = ","), "\n")
  if (is.character(x) && length(x) <= 3) cat("  ", n, "=", paste(x, collapse = ","), "\n")
}
cat("\npval_cont_check:\n")
print(res$pval_cont_check)
cat("\nflag counts:\n")
print(table(res$pval_cont_check$flag, useNA = "ifany"))

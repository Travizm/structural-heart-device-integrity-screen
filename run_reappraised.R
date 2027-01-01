# run_reappraised.R — Option B: run the published, rounding-aware baseline
# integrity analyses (reappraised 0.2) on the 17-trial structural-heart corpus.
.libPaths(c(path.expand("~/R/libs"), .libPaths()))
suppressPackageStartupMessages(library(reappraised))

ev <- "evidence"
cont <- read.csv(file.path(ev, "reappraised_cont.csv"), stringsAsFactors = FALSE)
cat_all <- read.csv(file.path(ev, "reappraised_cat_all.csv"), stringsAsFactors = FALSE)
cat("continuous rows:", nrow(cont), " studies:", length(unique(cont$study)), "\n")
cat("categorical rows:", nrow(cat_all), " studies:", length(unique(cat_all$study)), "\n")

## ---- continuous: distribution of baseline p-values -------------------------
pc <- tryCatch(load_clean(import = "no", file.cont = "cont", pval_cont = "yes",
                          format.cont = "wide", verbose = FALSE)$pval_cont_data,
               error = function(e) { cat("load_clean(cont) error:", conditionMessage(e), "\n"); NULL })
if (!is.null(pc)) {
  cat("pval_cont_data rows:", nrow(pc), "\n")
  res <- tryCatch(pval_cont_fn(pc, calc_refp = "y", seed = 1, sims = 200, btsp = 50, verbose = FALSE),
                  error = function(e) { cat("pval_cont_fn error:", conditionMessage(e), "\n"); NULL })
  if (!is.null(res)) {
    cat("\n--- pval_cont_fn: AUC of calculated p-values (expected 0.5) ---\n")
    print(res$all_results$pval_cont_auc_calculated_pvalues)
    cat("\nsummary of pval_cont_results:\n")
    print(summary(res$pval_cont_results))
    if (!is.null(res$pval_cont_check)) {
      cat("\npval_cont_check flagged (reported p outside possible range):\n")
      chk <- res$pval_cont_check
      print(chk[!is.na(chk$flag) & chk$flag != "", ])
    }
    saveRDS(res, file.path(ev, "reappraised_pval_cont_result.rds"))
  }
}

## ---- matching summary statistics ------------------------------------------
mm <- tryCatch(load_clean(import = "no", file.cont = "cont", match = "yes",
                          format.cont = "wide", verbose = FALSE)$match_data,
               error = function(e) { cat("load_clean(match) error:", conditionMessage(e), "\n"); NULL })
if (!is.null(mm)) {
  mr <- tryCatch(match_fn(mm, verbose = FALSE), error = function(e) { cat("match_fn error:", conditionMessage(e), "\n"); NULL })
  if (!is.null(mr)) { cat("\n--- match_fn ---\n"); print(mr$match_ft_all) }
}

## ---- categorical: all variables -------------------------------------------
ca <- tryCatch(load_clean(import = "no", file.cat = "cat_all", cat_all = "yes",
                          format.cat = "wide", verbose = FALSE)$cat_all_data,
               error = function(e) { cat("load_clean(cat_all) error:", conditionMessage(e), "\n"); NULL })
if (!is.null(ca)) {
  cat("\ncat_all_data rows:", nrow(ca), "\n")
  cr <- tryCatch(cat_all_fn(ca, verbose = FALSE), error = function(e) { cat("cat_all_fn error:", conditionMessage(e), "\n"); NULL })
  if (!is.null(cr)) { cat("\n--- cat_all_fn ---\n"); print(cr) }
}

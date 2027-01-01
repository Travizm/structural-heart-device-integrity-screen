.libPaths(c(path.expand("~/R/libs"), .libPaths()))
suppressPackageStartupMessages(library(reappraised))
ev <- "evidence"
cont <- read.csv(file.path(ev, "reappraised_cont.csv"), stringsAsFactors = FALSE)

ad <- tryCatch(load_clean(import = "no", file.cont = "cont", anova = "yes",
                          format.cont = "wide", verbose = FALSE)$anova_data,
               error = function(e) { cat("load_clean(anova) error:", conditionMessage(e), "\n"); NULL })
if (!is.null(ad)) {
  cat("anova_data rows:", nrow(ad), "studies:", length(unique(ad$study)), "\n")
  res <- tryCatch(anova_fn(ad, method = "orig", seed = 1, sims = 200, btsp = 50, verbose = FALSE),
                  error = function(e) { cat("anova_fn error:", conditionMessage(e), "\n"); NULL })
  if (!is.null(res)) {
    saveRDS(res, file.path(ev, "reappraised_anova_result.rds"))
    cat("names:", paste(names(res), collapse = ", "), "\n")
    for (n in names(res)) {
      x <- res[[n]]
      if (is.data.frame(x)) { cat("\n--", n, "--\n"); print(x) }
    }
  }
}

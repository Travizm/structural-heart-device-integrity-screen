.libPaths(c(path.expand("~/R/libs"), .libPaths()))
ev <- "evidence"
r <- readRDS(file.path(ev, "reappraised_pval_cont_result.rds"))
x <- as.data.frame(r$pval_cont_results)
out <- data.frame(study = x$study, variable = x$variable,
                  p_calc = x$pvalue_calc_from_summary_stats,
                  p_reported = x$reported_pvalue_numeric, stringsAsFactors = FALSE)
write.csv(out, file.path(ev, "continuous_p_calc.csv"), row.names = FALSE)
cat("rows:", nrow(out), "| with reported p:", sum(!is.na(out$p_reported)),
    "| studies:", length(unique(out$study)), "\n")


.libPaths(c(path.expand("~/R/libs"), .libPaths()))
ev <- "evidence"

r <- readRDS(file.path(ev, "reappraised_pval_cont_result.rds"))
a <- r$all_results
cat("=== pval_cont ===\n")
cat("AUC calculated:", tail(unlist(a$auc_data_calc$auc), 1), "\n")
cat("AUC reported  :", tail(unlist(a$auc_data_rep$auc), 1), "\n")
chk <- r$pval_cont_check
cat("check rows:", nrow(chk), "| any flag:", sum(chk$flag, na.rm = TRUE), "\n")
print(table(chk$flag, useNA = "ifany"))
cat("n reported p:", sum(!is.na(r$pval_cont_reported_pvalues)), "\n")

an <- readRDS(file.path(ev, "reappraised_anova_result.rds"))
cat("\n=== anova ===\n")
ap <- an$anova_pvalues
print(as.data.frame(ap))
cat("min studywise p:", min(ap[[ncol(ap)]], na.rm = TRUE), "\n")

cat("\n=== pval_cont by study (calculated p) ===\n")
pc <- r$pval_cont_calculated_pvalues
print(table(pc$study))

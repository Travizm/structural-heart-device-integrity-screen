.libPaths(c(path.expand("~/R/libs"), .libPaths()))
suppressPackageStartupMessages(library(reappraised))
ev <- "evidence"
cattbl <- read.csv(file.path(ev, "reappraised_cat_all.csv"), stringsAsFactors = FALSE)
# the all-NA third-arm columns break cat_all_fn's internal array arithmetic
cattbl$n3 <- NULL
cattbl$N3 <- NULL
ca <- load_clean(import = "no", file.cat = "cattbl", cat_all = "yes",
                 format.cat = "wide", verbose = FALSE)$cat_all_data
cat("cat_all_data rows:", nrow(ca), "studies:", length(unique(ca$study)),
    "vars:", length(unique(paste(ca$study, ca$var))), "\n")
res <- cat_all_fn(ca, verbose = FALSE)
saveRDS(res, file.path(ev, "reappraised_cat_all_result.rds"))
cat("\n--- abs distribution (number with characteristic per group) ---\n")
b <- res$cat_all_data_abs
print(as.data.frame(b))
cat("\nobs total:", sum(b$obs), " exp total:", round(sum(b$exp), 1), "\n")
cat("\n--- difference between groups ---\n")
d <- res$cat_all_data_df
print(as.data.frame(d))
cat("obs total:", sum(d$obs), " exp total:", round(sum(d$exp), 1), "\n")

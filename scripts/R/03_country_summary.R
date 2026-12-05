data <- read.delim(
  "results/tables/genome_amr_summary.tsv",
  stringsAsFactors = FALSE,
  check.names = FALSE
)

summary <- aggregate(
  data[["Unique AMR determinants"]],
  by = list(Country = data[["Country"]]),
  FUN = function(x) c(
    Genomes = length(x),
    Mean = round(mean(x), 1),
    Minimum = min(x),
    Maximum = max(x)
  )
)

summary_table <- data.frame(
  Country = summary$Country,
  summary$x
)

write.table(
  summary_table,
  "results/tables/country_summary_R.tsv",
  sep = "\t",
  row.names = FALSE,
  quote = FALSE
)

print(summary_table)
cat("\nSaved: results/tables/country_summary_R.tsv\n")

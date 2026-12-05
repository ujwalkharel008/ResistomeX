# ResistomeX: Country-level AMR comparison

data <- read.delim(
  "results/tables/genome_amr_summary.tsv",
  stringsAsFactors = FALSE,
  check.names = FALSE
)

data[["Unique AMR determinants"]] <-
  as.numeric(data[["Unique AMR determinants"]])

# Calculate country averages
country_avg <- aggregate(
  data[["Unique AMR determinants"]],
  by = list(Country = data[["Country"]]),
  FUN = mean
)

names(country_avg)[2] <- "Mean determinants"

country_avg <- country_avg[
  order(country_avg[["Mean determinants"]]),
]

# Create figure
png(
  "results/figures/country_amr_comparison.png",
  width = 1400,
  height = 900,
  res = 150
)

par(mar = c(5, 11, 4, 2))

barplot(
  country_avg[["Mean determinants"]],
  names.arg = country_avg[["Country"]],
  horiz = TRUE,
  las = 1,
  xlab = "Mean number of unique AMR determinants per genome",
  main = "AMR determinant detection by country",
  xlim = c(0, max(country_avg[["Mean determinants"]]) * 1.15)
)

dev.off()

cat("Figure saved: results/figures/country_amr_comparison.png\n")

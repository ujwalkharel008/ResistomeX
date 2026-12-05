# ResistomeX: Top AMR determinants

data <- read.delim(
  "results/tables/amr_determinant_frequency.tsv",
  stringsAsFactors = FALSE,
  check.names = FALSE
)

# Ensure genome counts are numeric
data[["Genome count"]] <- as.numeric(data[["Genome count"]])

# Sort by number of genomes
data <- data[order(-data[["Genome count"]]), ]

# Select top 15
top15 <- head(data, 15)

# Save figure
png(
  "results/figures/top15_amr_determinants.png",
  width = 1400,
  height = 900,
  res = 150
)

par(mar = c(5, 12, 4, 2))

barplot(
  rev(top15[["Genome count"]]),
  names.arg = rev(top15[["Element symbol"]]),
  horiz = TRUE,
  las = 1,
  xlim = c(0, 30),
  xlab = "Number of genomes (n = 30)",
  main = "Most frequently detected AMR determinants",
  cex.names = 0.85
)

dev.off()

cat("Figure saved: results/figures/top15_amr_determinants.png\n")

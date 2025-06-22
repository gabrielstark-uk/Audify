
# Safety Protocol Statistical Engine
cat("R Safety Statistical Engine: ACTIVE\n")

generate_safety_stats <- function() {
  n <- 100
  time_seq <- seq(0, 10, length.out = n)
  
  data.frame(
    time = time_seq,
    interference = sin(time_seq * 2) * 0.5 + 0.5 + rnorm(n, 0, 0.1),
    protection = cos(time_seq * 1.5) * 0.3 + 0.7 + rnorm(n, 0, 0.05),
    threat_prob = pmax(0, sin(time_seq * 3) * 0.4 + 0.3 + rnorm(n, 0, 0.1))
  )
}

while(TRUE) {
  stats <- generate_safety_stats()
  cat("R Stats - Mean Interference:", round(mean(stats$interference), 3), "\n")
  Sys.sleep(1)
}

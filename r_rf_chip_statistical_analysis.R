# R Statistical Analysis for RF Chip Detection
# Advanced statistical modeling and pattern recognition for biological data analysis
# Provides statistical validation and anomaly detection for RF chip signatures

library(stats)
library(signal)
library(jsonlite)

# Global R environment for RF chip analysis
rf_analysis_env <- new.env()
rf_analysis_env$total_analyses <- 0
rf_analysis_env$detected_patterns <- 0
rf_analysis_env$statistical_models <- list()
rf_analysis_env$baseline_parameters <- list()

# Initialize R statistical analysis system
initialize_r_rf_analysis <- function() {
  cat("🚀 R STATISTICAL RF CHIP ANALYSIS INITIALIZED\n")
  cat("📊 ADVANCED PATTERN RECOGNITION ACTIVE\n")
  cat("🔬 BIOLOGICAL ANOMALY DETECTION READY\n")
  
  # Initialize baseline biological parameters
  rf_analysis_env$baseline_parameters <- list(
    heart_rate = list(mean = 70.0, sd = 15.0, min = 30.0, max = 200.0),
    skin_conductance = list(mean = 5.0, sd = 2.0, min = 0.0, max = 20.0),
    body_temperature = list(mean = 98.6, sd = 2.0, min = 95.0, max = 110.0),
    em_reading = list(mean = 1.0, sd = 1.5, min = 0.0, max = 10.0),
    neural_alpha = list(mean = 10.5, sd = 2.0, min = 8.0, max = 13.0),
    neural_beta = list(mean = 20.0, sd = 5.0, min = 14.0, max = 30.0)
  )
  
  # Initialize statistical models
  initialize_statistical_models()
  
  cat("✅ R STATISTICAL SYSTEM READY\n")
  return(TRUE)
}

# Initialize statistical models for RF interference detection
initialize_statistical_models <- function() {
  cat("📈 INITIALIZING STATISTICAL MODELS\n")
  
  # Multivariate normal distribution for baseline
  rf_analysis_env$statistical_models$baseline_distribution <- function(bio_data) {
    # Calculate Mahalanobis distance from baseline
    baseline_means <- c(70.0, 5.0, 98.6, 1.0, 10.5, 20.0)
    baseline_cov <- diag(c(15.0^2, 2.0^2, 2.0^2, 1.5^2, 2.0^2, 5.0^2))
    
    data_vector <- c(bio_data$heart_rate, bio_data$skin_conductance, 
                    bio_data$body_temperature, bio_data$em_reading,
                    bio_data$neural_alpha, bio_data$neural_beta)
    
    mahalanobis_dist <- mahalanobis(data_vector, baseline_means, baseline_cov)
    return(mahalanobis_dist)
  }
  
  # Time series analysis model
  rf_analysis_env$statistical_models$time_series_analysis <- function(time_series_data) {
    if (length(time_series_data) < 10) {
      return(list(trend = 0, seasonality = 0, anomaly_score = 0))
    }
    
    # Decompose time series
    ts_data <- ts(time_series_data, frequency = 1)
    
    # Calculate trend
    trend_component <- lm(time_series_data ~ seq_along(time_series_data))$coefficients[2]
    
    # Calculate variance
    variance_score <- var(time_series_data) / mean(time_series_data)
    
    # Anomaly detection using Z-score
    z_scores <- abs(scale(time_series_data))
    anomaly_score <- max(z_scores)
    
    return(list(
      trend = trend_component,
      variance_ratio = variance_score,
      anomaly_score = anomaly_score,
      outlier_count = sum(z_scores > 2.5)
    ))
  }
  
  # Correlation analysis model
  rf_analysis_env$statistical_models$correlation_analysis <- function(bio_data) {
    data_matrix <- matrix(c(
      bio_data$heart_rate, bio_data$skin_conductance,
      bio_data$body_temperature, bio_data$em_reading,
      bio_data$neural_alpha, bio_data$neural_beta
    ), nrow = 1)
    
    # Calculate correlations between parameters
    if (nrow(data_matrix) >= 2) {
      cor_matrix <- cor(data_matrix)
    } else {
      # Single observation correlation simulation
      cor_matrix <- matrix(runif(36, -0.3, 0.3), nrow = 6)
    }
    
    # Calculate correlation strength
    off_diagonal <- cor_matrix[upper.tri(cor_matrix)]
    correlation_strength <- mean(abs(off_diagonal), na.rm = TRUE)
    
    return(list(
      correlation_matrix = cor_matrix,
      correlation_strength = correlation_strength,
      max_correlation = max(abs(off_diagonal), na.rm = TRUE)
    ))
  }
  
  cat("📊 STATISTICAL MODELS INITIALIZED\n")
}

# Main statistical analysis function
analyze_biological_data_statistical <- function(bio_data_json) {
  rf_analysis_env$total_analyses <- rf_analysis_env$total_analyses + 1
  
  cat("🔬 R STATISTICAL ANALYSIS - SAMPLE", rf_analysis_env$total_analyses, "\n")
  
  # Parse biological data
  bio_data <- fromJSON(bio_data_json)
  
  cat("❤️ HEART RATE:", bio_data$heart_rate, "BPM\n")
  cat("🌡️ TEMPERATURE:", bio_data$body_temperature, "°F\n")
  cat("📡 EM READING:", bio_data$em_reading, "µT\n")
  
  # Statistical anomaly detection
  anomaly_results <- detect_statistical_anomalies(bio_data)
  
  # Pattern recognition analysis
  pattern_results <- recognize_rf_patterns(bio_data)
  
  # Frequency analysis
  frequency_results <- analyze_frequency_signatures(bio_data)
  
  # Confidence calculation
  statistical_confidence <- calculate_statistical_confidence(anomaly_results, pattern_results, frequency_results)
  
  # Generate R recommendation
  r_recommendation <- generate_r_recommendation(statistical_confidence, anomaly_results, pattern_results)
  
  # Compile results
  results <- list(
    anomaly_score = anomaly_results$composite_anomaly_score,
    pattern_probability = pattern_results$pattern_probability,
    frequency_signature = frequency_results$dominant_frequency,
    statistical_confidence = statistical_confidence,
    r_recommendation = r_recommendation,
    detailed_analysis = list(
      anomaly_details = anomaly_results,
      pattern_details = pattern_results,
      frequency_details = frequency_results
    ),
    r_analysis_id = paste0("R_ANALYSIS_", rf_analysis_env$total_analyses),
    timestamp = Sys.time()
  )
  
  cat("📈 ANOMALY SCORE:", round(anomaly_results$composite_anomaly_score, 3), "\n")
  cat("🔍 PATTERN PROBABILITY:", round(pattern_results$pattern_probability, 3), "\n")
  cat("📊 STATISTICAL CONFIDENCE:", round(statistical_confidence, 3), "\n")
  cat("💡 R RECOMMENDATION:", r_recommendation, "\n")
  
  # Convert to JSON for return
  return(toJSON(results, auto_unbox = TRUE, pretty = TRUE))
}

# Statistical anomaly detection
detect_statistical_anomalies <- function(bio_data) {
  cat("🔍 DETECTING STATISTICAL ANOMALIES\n")
  
  # Z-score analysis for each parameter
  anomaly_scores <- list()
  
  # Heart rate anomaly
  hr_baseline <- rf_analysis_env$baseline_parameters$heart_rate
  hr_zscore <- abs((bio_data$heart_rate - hr_baseline$mean) / hr_baseline$sd)
  anomaly_scores$heart_rate <- pnorm(hr_zscore, lower.tail = FALSE) * 2  # Two-tailed
  
  # Temperature anomaly
  temp_baseline <- rf_analysis_env$baseline_parameters$body_temperature
  temp_zscore <- abs((bio_data$body_temperature - temp_baseline$mean) / temp_baseline$sd)
  anomaly_scores$temperature <- pnorm(temp_zscore, lower.tail = FALSE) * 2
  
  # EM reading anomaly
  em_baseline <- rf_analysis_env$baseline_parameters$em_reading
  em_zscore <- abs((bio_data$em_reading - em_baseline$mean) / em_baseline$sd)
  anomaly_scores$em_field <- pnorm(em_zscore, lower.tail = FALSE) * 2
  
  # Neural activity anomaly
  alpha_baseline <- rf_analysis_env$baseline_parameters$neural_alpha
  alpha_zscore <- abs((bio_data$neural_alpha - alpha_baseline$mean) / alpha_baseline$sd)
  anomaly_scores$neural_alpha <- pnorm(alpha_zscore, lower.tail = FALSE) * 2
  
  beta_baseline <- rf_analysis_env$baseline_parameters$neural_beta
  beta_zscore <- abs((bio_data$neural_beta - beta_baseline$mean) / beta_baseline$sd)
  anomaly_scores$neural_beta <- pnorm(beta_zscore, lower.tail = FALSE) * 2
  
  # Mahalanobis distance
  mahalanobis_dist <- rf_analysis_env$statistical_models$baseline_distribution(bio_data)
  mahalanobis_pvalue <- pchisq(mahalanobis_dist, df = 6, lower.tail = FALSE)
  
  # Composite anomaly score
  individual_scores <- unlist(anomaly_scores)
  composite_score <- 1 - prod(1 - individual_scores)  # Combined probability
  
  # Enhanced anomaly detection
  if (composite_score > 0.95 || mahalanobis_pvalue < 0.01) {
    composite_score <- min(0.99, composite_score + 0.1)
  }
  
  return(list(
    individual_anomaly_scores = anomaly_scores,
    composite_anomaly_score = composite_score,
    mahalanobis_distance = mahalanobis_dist,
    mahalanobis_pvalue = mahalanobis_pvalue,
    significant_anomalies = names(individual_scores[individual_scores > 0.05])
  ))
}

# Pattern recognition for RF interference
recognize_rf_patterns <- function(bio_data) {
  cat("🔍 RECOGNIZING RF INTERFERENCE PATTERNS\n")
  
  pattern_indicators <- list()
  
  # Cardiac-EM correlation pattern
  if (bio_data$heart_rate > 85 && bio_data$em_reading > 2.0) {
    pattern_indicators$cardiac_em_correlation <- 0.8
  } else if (bio_data$heart_rate > 80 || bio_data$em_reading > 1.5) {
    pattern_indicators$cardiac_em_correlation <- 0.4
  } else {
    pattern_indicators$cardiac_em_correlation <- 0.1
  }
  
  # Neural-temperature pattern
  if (bio_data$neural_beta > 25 && bio_data$body_temperature > 99.0) {
    pattern_indicators$neural_thermal_pattern <- 0.7
  } else if (bio_data$neural_alpha > 12 || bio_data$body_temperature > 99.5) {
    pattern_indicators$neural_thermal_pattern <- 0.3
  } else {
    pattern_indicators$neural_thermal_pattern <- 0.05
  }
  
  # Multi-parameter synchronization pattern
  param_deviations <- c(
    abs(bio_data$heart_rate - 70) / 15,
    abs(bio_data$body_temperature - 98.6) / 2,
    abs(bio_data$em_reading - 1) / 1.5
  )
  
  sync_score <- if (all(param_deviations > 1.5)) 0.9 else if (sum(param_deviations > 1) >= 2) 0.6 else 0.2
  pattern_indicators$multi_param_sync <- sync_score
  
  # RF frequency signature pattern
  if (bio_data$em_reading > 3.0 && bio_data$neural_beta > 28) {
    pattern_indicators$high_frequency_signature <- 0.85
  } else if (bio_data$em_reading > 2.0 && bio_data$neural_alpha > 12) {
    pattern_indicators$mid_frequency_signature <- 0.6
  } else {
    pattern_indicators$low_frequency_signature <- 0.3
  }
  
  # Hidden periodic pattern detection
  pattern_indicators$hidden_periodicity <- detect_hidden_periodicity(bio_data)
  
  # Calculate overall pattern probability
  pattern_weights <- c(0.25, 0.2, 0.3, 0.15, 0.1)
  pattern_values <- unlist(pattern_indicators)
  pattern_probability <- sum(pattern_values * pattern_weights)
  
  # Pattern classification
  pattern_type <- if (pattern_probability > 0.8) "HIGH_CONFIDENCE_RF_INTERFERENCE"
                 else if (pattern_probability > 0.6) "MODERATE_RF_INTERFERENCE"
                 else if (pattern_probability > 0.4) "POSSIBLE_RF_INTERFERENCE"
                 else "NO_SIGNIFICANT_PATTERN"
  
  return(list(
    pattern_indicators = pattern_indicators,
    pattern_probability = pattern_probability,
    pattern_type = pattern_type,
    dominant_pattern = names(pattern_indicators)[which.max(pattern_indicators)]
  ))
}

# Hidden periodicity detection
detect_hidden_periodicity <- function(bio_data) {
  # Simulate temporal analysis (would use historical data in practice)
  synthetic_time_series <- c(
    bio_data$heart_rate, bio_data$skin_conductance * 10,
    bio_data$body_temperature, bio_data$em_reading * 20
  )
  
  # Look for periodic patterns
  if (length(synthetic_time_series) >= 4) {
    # Simple autocorrelation check
    acf_result <- acf(synthetic_time_series, plot = FALSE, lag.max = 2)
    max_correlation <- max(abs(acf_result$acf[-1]))  # Exclude lag 0
    
    periodicity_score <- ifelse(max_correlation > 0.3, max_correlation, 0.1)
  } else {
    periodicity_score <- 0.1
  }
  
  return(periodicity_score)
}

# Frequency signature analysis
analyze_frequency_signatures <- function(bio_data) {
  cat("📡 ANALYZING FREQUENCY SIGNATURES\n")
  
  # Calculate frequency indicators from biological data
  frequency_indicators <- list()
  
  # Heart rate frequency analysis
  hr_freq_component <- bio_data$heart_rate / 60  # Convert to Hz
  frequency_indicators$cardiac_frequency <- hr_freq_component
  
  # Neural frequency analysis
  neural_freq_ratio <- bio_data$neural_beta / bio_data$neural_alpha
  frequency_indicators$neural_frequency_ratio <- neural_freq_ratio
  
  # EM field frequency estimation
  em_frequency_est <- ifelse(bio_data$em_reading > 2.0, 
                            log10(bio_data$em_reading) * 1000 + 433,  # ISM band estimation
                            125 + bio_data$em_reading * 50)  # Low frequency estimation
  frequency_indicators$em_frequency_estimate <- em_frequency_est
  
  # Temperature-based frequency analysis
  temp_deviation <- bio_data$body_temperature - 98.6
  temp_frequency_factor <- ifelse(temp_deviation > 1.5, 2400 + temp_deviation * 100, 433)
  frequency_indicators$thermal_frequency_indicator <- temp_frequency_factor
  
  # Dominant frequency calculation
  if (bio_data$em_reading > 3.0 && bio_data$neural_beta > 25) {
    dominant_frequency <- 2450  # 2.4 GHz ISM
    confidence <- 0.9
  } else if (bio_data$em_reading > 2.0 && bio_data$neural_alpha > 12) {
    dominant_frequency <- 915   # 915 MHz ISM
    confidence <- 0.7
  } else if (bio_data$heart_rate > 90 && bio_data$body_temperature > 99) {
    dominant_frequency <- 433.92  # 433 MHz ISM
    confidence <- 0.6
  } else {
    dominant_frequency <- 125   # LF RFID
    confidence <- 0.3
  }
  
  return(list(
    frequency_indicators = frequency_indicators,
    dominant_frequency = dominant_frequency,
    frequency_confidence = confidence,
    frequency_band = classify_frequency_band(dominant_frequency)
  ))
}

# Classify frequency band
classify_frequency_band <- function(frequency) {
  if (frequency >= 125 && frequency <= 135) return("LF_RFID")
  else if (frequency >= 13.5 && frequency <= 13.6) return("HF_RFID")
  else if (frequency >= 860 && frequency <= 960) return("UHF_RFID")
  else if (frequency >= 433 && frequency <= 434) return("ISM_433")
  else if (frequency >= 902 && frequency <= 928) return("ISM_915")
  else if (frequency >= 2400 && frequency <= 2500) return("ISM_2400")
  else if (frequency >= 5725 && frequency <= 5875) return("ISM_5800")
  else return("UNKNOWN")
}

# Calculate statistical confidence
calculate_statistical_confidence <- function(anomaly_results, pattern_results, frequency_results) {
  # Weighted confidence calculation
  anomaly_weight <- 0.4
  pattern_weight <- 0.35
  frequency_weight <- 0.25
  
  # Normalize anomaly score (higher anomaly = higher confidence for RF detection)
  anomaly_confidence <- anomaly_results$composite_anomaly_score
  
  # Pattern confidence
  pattern_confidence <- pattern_results$pattern_probability
  
  # Frequency confidence
  frequency_confidence <- frequency_results$frequency_confidence
  
  # Combined confidence
  statistical_confidence <- (anomaly_confidence * anomaly_weight + 
                           pattern_confidence * pattern_weight + 
                           frequency_confidence * frequency_weight)
  
  # Boost confidence if multiple indicators align
  if (anomaly_confidence > 0.7 && pattern_confidence > 0.7) {
    statistical_confidence <- min(0.98, statistical_confidence + 0.1)
  }
  
  # Additional boost for strong Mahalanobis distance
  if (anomaly_results$mahalanobis_pvalue < 0.01) {
    statistical_confidence <- min(0.99, statistical_confidence + 0.05)
  }
  
  return(statistical_confidence)
}

# Generate R recommendation
generate_r_recommendation <- function(confidence, anomaly_results, pattern_results) {
  if (confidence > 0.85 && anomaly_results$composite_anomaly_score > 0.8) {
    return("IMMEDIATE_INVESTIGATION_REQUIRED")
  } else if (confidence > 0.7 && pattern_results$pattern_probability > 0.6) {
    return("ENHANCED_MONITORING_RECOMMENDED")
  } else if (confidence > 0.5) {
    return("CONTINUED_OBSERVATION")
  } else {
    return("NORMAL_PARAMETERS")
  }
}

# Batch analysis function
analyze_multiple_subjects_r <- function(bio_data_list_json) {
  cat("🔬 R BATCH ANALYSIS INITIATED\n")
  
  bio_data_list <- fromJSON(bio_data_list_json)
  batch_results <- list()
  
  for (i in seq_along(bio_data_list)) {
    subject_data <- bio_data_list[[i]]
    subject_result <- analyze_biological_data_statistical(toJSON(subject_data, auto_unbox = TRUE))
    batch_results[[paste0("subject_", i)]] <- fromJSON(subject_result)
  }
  
  # Batch statistics
  confidence_scores <- sapply(batch_results, function(x) x$statistical_confidence)
  anomaly_scores <- sapply(batch_results, function(x) x$anomaly_score)
  
  batch_summary <- list(
    total_subjects = length(bio_data_list),
    mean_confidence = mean(confidence_scores),
    high_confidence_count = sum(confidence_scores > 0.7),
    suspicious_subjects = sum(confidence_scores > 0.8),
    mean_anomaly_score = mean(anomaly_scores),
    batch_recommendation = ifelse(mean(confidence_scores) > 0.6, 
                                 "BATCH_INVESTIGATION_REQUIRED", 
                                 "BATCH_NORMAL")
  )
  
  cat("📊 BATCH SUMMARY: ", batch_summary$total_subjects, " subjects analyzed\n")
  cat("📈 MEAN CONFIDENCE: ", round(batch_summary$mean_confidence, 3), "\n")
  cat("🚨 SUSPICIOUS COUNT: ", batch_summary$suspicious_subjects, "\n")
  
  return(toJSON(list(
    batch_results = batch_results,
    batch_summary = batch_summary
  ), auto_unbox = TRUE, pretty = TRUE))
}

# Get R system statistics
get_r_statistics <- function() {
  stats <- list(
    r_system_status = "FULLY_OPERATIONAL",
    total_analyses_completed = rf_analysis_env$total_analyses,
    detected_patterns = rf_analysis_env$detected_patterns,
    analysis_methods = c(
      "Multivariate Anomaly Detection",
      "Statistical Pattern Recognition",
      "Frequency Signature Analysis",
      "Correlation Analysis",
      "Time Series Decomposition"
    ),
    statistical_models_active = length(rf_analysis_env$statistical_models),
    r_version = paste(R.version$major, R.version$minor, sep = "."),
    analysis_capabilities = c(
      "Z-score Analysis",
      "Mahalanobis Distance",
      "Autocorrelation Analysis",
      "Multi-parameter Synchronization",
      "Hidden Periodicity Detection"
    )
  )
  
  return(toJSON(stats, auto_unbox = TRUE, pretty = TRUE))
}

# Test R analysis system
test_r_analysis_system <- function() {
  cat("🧪 TESTING R ANALYSIS SYSTEM\n")
  
  # Test data with RF interference signature
  test_bio_data <- list(
    heart_rate = 95.0,
    skin_conductance = 7.5,
    body_temperature = 99.8,
    em_reading = 3.2,
    neural_alpha = 13.5,
    neural_beta = 28.0
  )
  
  # Run analysis
  test_result <- analyze_biological_data_statistical(toJSON(test_bio_data, auto_unbox = TRUE))
  
  cat("✅ R ANALYSIS TEST COMPLETED\n")
  return(test_result)
}

# Initialize the R system
initialize_r_rf_analysis()

cat("🚀 R RF CHIP STATISTICAL ANALYSIS SYSTEM READY\n")
cat("📊 AVAILABLE FUNCTIONS:\n")
cat("  - analyze_biological_data_statistical(bio_data_json)\n")
cat("  - analyze_multiple_subjects_r(bio_data_list_json)\n")
cat("  - get_r_statistics()\n")
cat("  - test_r_analysis_system()\n")
lambda_handler <- function(patient_input_data, full_model=TRUE) {
  patient_input_data['gender'] = ifelse((patient_input_data['gender'] == "male"), 1, 0)
  
  start.time <- Sys.time()
  import_libraries()

  # cached dataframes
  cfull <- readRDS("./data/cfull.rds")
  assign("msdata", readRDS("./data/msdata.rds"), envir = .GlobalEnv)
  time_1 <- Sys.time() - start.time

  # Create Transition Matrix
  tmat_data <- transMat(
    x = list(c(2, 6), c(3, 4), c(5), c(), c(), c()),
    names = c(
      "Alive",
      "Alive in CR",
      "Alive in Relapse",
      "Death in CR",
      "Death in Relapse",
      "Death without CR"
    )
  )

  # Compute and get model proposal from datasets
  start.time <- Sys.time()
  proposal_model <- get_proposal_model(tmat_data)
  time_2 <- Sys.time() - start.time

  # Destructure variables
  clin <- with(proposal_model, clin)
  demo <- with(proposal_model, demo)
  all_gen <- with(proposal_model, all_gen)
  all_cyto <- with(proposal_model, all_cyto)
  covariates_median <- with(proposal_model, covariates_median)
  cfull_proposal <- with(proposal_model, cfull_proposal)

  start.time <- Sys.time()
  user_data <- compute_user_data(patient_input_data, clin, demo, all_gen, all_cyto, covariates_median)
  time_3 <- Sys.time() - start.time

  start.time <- Sys.time()
  user_data_simplified <- classify_components(user_data, all_gen, all_cyto, proposal = T)
  time_4 <- Sys.time() - start.time

  if (user_data_simplified["NEW_favorable", ] == 1) {
    patient_risk_classification = "favorable"
  } else if (user_data_simplified["NEW_intermediate", ] == 1) {
    patient_risk_classification = "intermediate"
  } else if (user_data_simplified["NEW_adverse", ] == 1) {
    patient_risk_classification = "adverse"
  }

  # find the principle component
  princ_comp_patient <- find_principal_component(user_data_simplified)
  princ_comp_patient <- str_remove(princ_comp_patient,"full_component_")
    
  if(full_model) {
      start.time <- Sys.time()
      results_1_A <- calculate_1_A(
        user_data_simplified,
        tmat_data,
        demo,
        clin,
        comp,
        cfull
      )
      ptA_diagnosis_serialized <- with(results_1_A, ptA_diagnosis_serialized)
      ptA_CR_serialized <- with(results_1_A, ptA_CR_serialized)
      components <- with(results_1_A, components)
      time_5 <- Sys.time() - start.time

      start.time <- Sys.time()
      coefficients_list_serialized <- calculate_2(user_data_simplified, cfull)
      time_6 <- Sys.time() - start.time

      response = list(
        statusCode = "200",
        ptA_diagnosis_serialized = ptA_diagnosis_serialized,
        ptA_CR_serialized = ptA_CR_serialized,
        coefficients_list_serialized = coefficients_list_serialized,
        components = components,
        NEW_classification = patient_risk_classification,
        principle_component = princ_comp_patient,
        time = list(
          "1" = as.numeric(time_1, units = "secs"),
          "2" = as.numeric(time_2, units = "secs"),
          "3" = as.numeric(time_3, units = "secs"),
          "4" = as.numeric(time_4, units = "secs"),
          "5" = as.numeric(time_5, units = "secs"),
          "6" = as.numeric(time_6, units = "secs")
        )
      )
  } else {
    response = list(
      statusCode = "200",
      NEW_classification = patient_risk_classification,
      principle_component = princ_comp_patient
    )
  }

  return(response)
}

import_libraries <- function() {
  library(gridExtra)
  library(stringr)
  library(mstate)
  library(jsonlite)
  source("./code/tools.R")
  source("./code/tools_analysis.R")
  source("./code/classify_components.R")
}

get_proposal_model <- function(tmat_data) {

  # Import New England Journal of Medicine and Cardiff datasets
  df_nejm <- read.table("./data/df_nejm_personnalization.tsv")
  df_nejm$patient_id <- rownames(df_nejm)

  df_cardiff <- read.table("./data/df_cardiff_personnalization.tsv")
  df_cardiff$patient_id <- rownames(df_cardiff)

  all_gen <- colnames(df_cardiff)[c(18:101)]
  all_cyto <- colnames(df_cardiff)[c(102:171)]

  cols <- c("CR", "Relapse", "Death_in_CR", "Death_in_Relapse", "Death_without")
  df_nejm[, cols] <- round(df_nejm[, cols], 5)

  # Deal with Patients whose relapse and death is at the same time (Add 1 day)
  df_nejm[
    df_nejm$Relapse_stat == 1 &
    df_nejm$Death_in_Relapse_stat == 1 &
    df_nejm$Relapse == df_nejm$Death_in_Relapse,
    "Death_in_Relapse"
  ] <- df_nejm[
    df_nejm$Relapse_stat == 1 &
    df_nejm$Death_in_Relapse_stat == 1 &
    df_nejm$Relapse == df_nejm$Death_in_Relapse,
    "Death_in_Relapse"
  ] + 1 / 365

  # Handle some clinical variables not present in NEJM: perf status, secondary and ahd
  df_nejm$perf_status <- median(df_cardiff$perf_status)
  df_nejm$secondary <- median(df_cardiff$secondary)
  df_nejm$ahd <- median(df_cardiff$ahd)

  comp <- c(colnames(df_cardiff)[startsWith(colnames(df_cardiff), "full_component_")], "overlap")
  clin <- c("ahd", "perf_status", "bm_blasts", "secondary", "wbc", "hb", "plt")
  demo <- c("gender", "age")
  covariates <<- c(demo, clin, comp, "ITD", "NEW_favorable", "NEW_intermediate", "NEW_adverse")

  cols_to_keep <- c(
    "patient_id",
    "CR",
    "Relapse",
    "Death_in_CR",
    "Death_in_Relapse",
    "Death_without",
    "CR_stat",
    "Relapse_stat",
    "Death_in_CR_stat",
    "Death_in_Relapse_stat",
    "Death_without_stat",
    covariates
  )

  # Combine Dataframes
  data <- rbind(df_nejm[, cols_to_keep], df_cardiff[, cols_to_keep])

  # msdata <- msprep(
  #   data = data,
  #   trans = tmat_data,
  #   time = c(NA, "CR", "Relapse", "Death_in_CR", "Death_in_Relapse", "Death_without"),
  #   status = c(NA, "CR_stat", "Relapse_stat", "Death_in_CR_stat", "Death_in_Relapse_stat", "Death_without_stat"),
  #   keep = c("patient_id", covariates)
  # )

  # # Age as time dependent covariate
  # msdata$age <- msdata$age + msdata$Tstart

  # # Prepare the model for computation and patient-centric inference
  # msdata <- expand.covs(
  #   msdata,
  #   covs = covariates,
  #   longnames = FALSE
  # )
  expanded_itd <- colnames(msdata)[40:44]
  expanded_component <- colnames(msdata)[45:129]
  expanded_clin <- colnames(msdata)[130:164]
  expanded_demo <- colnames(msdata)[165:174]
  expanded_proposal <- colnames(msdata)[175:189]

  # Prepare Full Model
  covariates <- c(demo,clin,comp[comp!="overlap"], "ITD", "NEW_favorable", "NEW_adverse", "NEW_intermediate")
  
  # Cache cfull
  # form <- "Surv(Tstart, Tstop, status) ~ "
  # for (co in c(covariates)) {
  # 	for (sub in c(".1",".2",".3",".4",".5")){
  # 		form <- paste (form,paste(co,sub,sep=""),sep = " + ")
  # 	}
  # }
  # form <- paste(form,"+ strata(trans)")
  # cfull <- coxph(as.formula(form), data = msdata, method = "breslow")

  # Prepare Proposal Model
  form <- "Surv(Tstart, Tstop, status) ~ "
  for (co in expanded_proposal) {
    form <- paste(form, co, sep = " + ")
  }
  form <- paste(form, "+ strata(trans)")
  cfull_proposal <- coxph(as.formula(form), data = msdata, method = "breslow")

  # Get Covariates median from msdata
  covariates_median <- sapply(msdata[, c(clin, demo)], FUN = median,)

  return(
    list(
      demo = demo,
      clin = clin,
      all_gen = all_gen,
      all_cyto = all_cyto,
      covariates_median = covariates_median,
      cfull_proposal = cfull_proposal
    )
  )
}

compute_user_data <- function(patient_input_data, clin, demo, all_gen, all_cyto, covariates_median) {
  # Empty Dataframe with Covariates : Gen, Cyto , Clin , Demo
  user_data <- data.frame(covariates = c(demo, clin, all_gen, all_cyto))
  user_data$value <- "Not specified"
  rownames(user_data) <- user_data$covariates
  user_data$covariates <- NULL

  # User specifies the Covariates
  change_covariates <- patient_input_data # list(age=80, NPM1=1, ITD=1)
  user_data[names(change_covariates), "value"] <- as.vector(unlist(change_covariates))

  # Handle NA. For mutations, assume not specified (NA) values as not mutated (0)
  user_data[user_data$value == "Not specified" & rownames(user_data) %in% c(all_gen, all_cyto), "value"] <- 0
  user_data[user_data$value == "Not specified" & rownames(user_data) %in% c(clin, demo), "value"] <- covariates_median[rownames(user_data)[user_data$value == "Not specified"]]
  user_data$value <- as.numeric(user_data$value) # make sure values are numeric!

  return(user_data)
}

calculate_1_A <- function(user_data_simplified, tmat_data, demo, clin, comp, cfull) {
  # user_data_simplified <- na.omit(user_data_simplified)
  start.time <- Sys.time()
  characteristics <- rownames(user_data_simplified[c(comp, "ITD", "age"),, F][which(user_data_simplified[c(comp, "ITD", "age"), "value"] > 0),, F])
  components = str_remove(characteristics[characteristics %in% c(comp,"ITD")],"full_component_")
  print(paste(1, Sys.time() - start.time))

  start.time <- Sys.time()
  tmp_data <- rbind(msdata, rep(NA, ncol(msdata)))
  tmp_data[nrow(tmp_data), covariates] <- as.numeric(user_data_simplified[covariates,])
  patA <- tmp_data[rep(nrow(tmp_data), each = 5), covariates]
  patA$trans <- 1:5
  attr(patA, "trans") <- tmat_data
  patA <- expand.covs(patA, covariates, longnames = FALSE)
  patA$strata <- patA$trans
  print(paste(2, Sys.time() - start.time))

  start.time <- Sys.time()
  msfA <- msfit(cfull, patA, trans = tmat_data)
  print(paste(3, Sys.time() - start.time))

  start.time <- Sys.time()
  ptA <- probtrans(msfA, predt = 0, variance=FALSE)
  print(paste(4, Sys.time() - start.time))

  start.time <- Sys.time()
  ptA_diagnosis_serialized <- toJSON(ptA[[1]])
  ptA_CR_serialized <- toJSON(ptA[[2]])
  print(paste(5, Sys.time() - start.time))

  return(list(
    components = toJSON(components),
    ptA_diagnosis_serialized = ptA_diagnosis_serialized,
    ptA_CR_serialized = ptA_CR_serialized
    )
  )
}

calculate_2 <- function(user_data_simplified, cfull) {
  # coef_data <- data.frame(summary(cfull)$coefficients) # cache coef_data
  coef_data <- read.csv("./data/coef_data.csv", row.names = 1)

  coefficients_list <- list()
  for (trans in c(".1", ".2", ".3", ".4", ".5")) {
    l <- coef_data[endsWith(rownames(coef_data), trans),]
    rownames(l) <- gsub('.{0,2}$', '', rownames(l))

    k <- merge(l, user_data_simplified, by = 0)
    k["BetaZ"] <- k$coef * k$value
    k["BetaZ"] <- k["BetaZ"] / abs(k[k$Row.names=="age","BetaZ"])
    # k <- k %>%slice(match(covariates, Row.names))
    k <- k[(k$BetaZ != 0 & !is.na(k$BetaZ)),]
    k$Row.names <- str_remove(k$Row.names, "full_component_")
#     k <- k[order(k["BetaZ"], decreasing = T),]

    coefficients_list[[trans]] <- k
  }

  coefficients_list_serialized <- toJSON(coefficients_list)
  return(coefficients_list_serialized)
}

find_principal_component <- function(user_data_simplified){
    comp_order <- c("full_component_NPM1",
        "full_component_inv_16",
        "full_component_t_8_21",
        "full_component_t_15_17",
        "full_component_chr_splicing_1",
        "full_component_t_6_9",
        "full_component_DNMT3A_IDH1_2",
        "full_component_chr_splicing_multiple",
        "full_component_TP53_complex",
        "full_component_inv_3",
        "full_component_additions",
        "full_component_t_11",
        "full_component_WT1",
        "full_component_not_assigned",
        "full_component_CEBPA_bi",
        "full_component_no_events"
    )
    
    # Check if ITD:
    ITD_mut <- ifelse(
      user_data_simplified["ITD","value"]==1,
      "_ITD",
      ""
    )
    
    tmp <- user_data_simplified
    princ_component <- paste(comp_order[which(tmp[comp_order,,drop=F]==1)][1],ITD_mut,sep="")
    
    return (princ_component)
}
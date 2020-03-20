lambda_handler <- function(name, age) {
	import_libraries()
	first_step_result <- first_step()
	clin <- with(first_step_result, clin)
	demo <- with(first_step_result, demo)
	all_gen <- with(first_step_result, all_gen)
	all_cyto <- with(first_step_result, all_cyto)
	covariates_median <- with(first_step_result, covariates_median)
	user_data = second_step(clin, demo, all_gen, all_cyto, covariates_median)

	return(paste(name, age))
}


import_libraries <- function() {
	library(gridExtra)
	library(stringr)
	library(mstate)
	source("./code/tools.R")
	source("./code/tools_analysis.R")
	source("./code/classify_components.R")
	# library("colorspace")
}

first_step <- function() {
	df_nejm <- read.table("./data/df_nejm_personnalization.tsv")
	df_nejm$patient_id <- rownames(df_nejm)

	df_cardiff <- read.table("./data/df_cardiff_personnalization.tsv")
	df_cardiff$patient_id <- rownames(df_cardiff)

	all_gen <- colnames(df_cardiff)[c(18:101)]
	all_cyto <- colnames(df_cardiff)[c(102:171)]

	# Deal with Patients that experienced relapse and death at the same time ( we add 1 day between the 2 events)
	df_nejm[,c("CR","Relapse","Death_in_CR",
                  "Death_in_Relapse","Death_without")] <- round(df_nejm[,c("CR","Relapse","Death_in_CR",
                  "Death_in_Relapse","Death_without")],5)

	df_nejm[
		df_nejm$Relapse_stat==1 & 
		df_nejm$Death_in_Relapse_stat==1 & 
		df_nejm$Relapse==df_nejm$Death_in_Relapse,
		"Death_in_Relapse"] <- df_nejm[
										df_nejm$Relapse_stat==1 & 
										df_nejm$Death_in_Relapse_stat==1 &
                                        df_nejm$Relapse==df_nejm$Death_in_Relapse & 
										df_nejm$Relapse==df_nejm$Death_in_Relapse,
										"Death_in_Relapse"] + 1/365

	## Handle some clinical variables because not present in NEJM : perf status , secondary and ahd 
	df_nejm$perf_status <- median(df_cardiff$perf_status)
	df_nejm$secondary <- median(df_cardiff$secondary)
	df_nejm$ahd <- median(df_cardiff$ahd)

	comp <- c(colnames(df_cardiff)[startsWith(colnames(df_cardiff),"full_component_")],"overlap")
	clin <- c("ahd","perf_status","bm_blasts","secondary","wbc","hb","plt")
	demo <- c("gender","age")

	cols_to_keep <- c("patient_id","CR","Relapse","Death_in_CR",
					"Death_in_Relapse","Death_without",
					"CR_stat","Relapse_stat","Death_in_CR_stat",
					"Death_in_Relapse_stat","Death_without_stat",
				c("ITD",comp,clin,demo,"NEW_favorable","NEW_intermediate","NEW_adverse"))


	# Combine Dataframes
	data <- rbind(df_nejm[,cols_to_keep],df_cardiff[,cols_to_keep])
	# Create Transition Matrix
	tmat_data <- transMat(x = list(c(2,6), c(3, 4), c(5), c(),c(),c()), names = c("Alive", "Alive in CR", "Alive in Relapse", "Death in CR" ,"Death in Relapse", "Death without CR"))

	msdata <- msprep(data = data, trans = tmat_data, 
					time = c(NA, "CR", "Relapse","Death_in_CR","Death_in_Relapse","Death_without"), 
					status = c(NA, "CR_stat", "Relapse_stat", "Death_in_CR_stat","Death_in_Relapse_stat","Death_without_stat"),
					keep=c("patient_id","ITD",comp,clin,demo,"NEW_favorable","NEW_intermediate","NEW_adverse"))
	# Age as time dependent covariate
	msdata$age <- msdata$age + msdata$Tstart

	# Prepare the model for computation and patient-centric inference

	msdata <- expand.covs(msdata, covs = c("ITD",comp,clin,demo,"NEW_favorable","NEW_intermediate","NEW_adverse"), longnames = FALSE)
	expanded_itd <- colnames(msdata)[40:44]
	expanded_component <- colnames(msdata)[45:129]
	expanded_clin <- colnames(msdata)[130:164]
	expanded_demo <- colnames(msdata)[165:174]
	expanded_proposal <- colnames(msdata)[175:189]

	# Prepare Proposal Model
	form <- "Surv(Tstart, Tstop, status) ~ "
	for (co in expanded_proposal){
		form <- paste (form,co,sep = " + ")
	}
	form <- paste(form,"+ strata(trans)")
	cfull_proposal <- coxph(as.formula(form), data = msdata, method = "breslow")

	### Get Covariates median from msdata
	covariates_median <- sapply(msdata[,c(clin,demo)], FUN=median,)

	return(list(demo=demo, clin=clin, all_gen=all_gen, all_cyto=all_cyto, covariates_median=covariates_median))
}

second_step <- function(clin, demo, all_gen, all_cyto, covariates_median) {
	# Empty Dataframe with Covariates : Gen, Cyto , Clin , Demo
	user_data <- data.frame(covariates = c(demo,clin,all_gen,all_cyto))
	user_data$value <- "Not specified"
	rownames(user_data) <- user_data$covariates
	user_data$covariates <- NULL

	# User specifies the Covariates
	change_covariates <- list(age=80,NPM1=1,ITD=1)
	user_data[names(change_covariates),"value"] <- as.vector(unlist(change_covariates))

	# Handle Not Specified Values 
	# For mutations ,I assume that not specified corresponds to not mutated
	user_data[user_data$value=="Not specified" & rownames(user_data) %in% c(all_gen,all_cyto) ,"value"] <- 0
	user_data[user_data$value=="Not specified" & rownames(user_data) %in% c(clin,demo) ,"value"] <- covariates_median[rownames(user_data)[user_data$value=="Not specified"]]
	user_data$value <- as.numeric(user_data$value)  ### make sure values are numeric!

	return(user_data)
}

plot_and_serialize <- function(name, age) {

	library(RCurl)
	library(survival)
	
	data(veter)

	km_fit <- survfit(Surv(time, status) ~ 1, data=veteran)
	print(km_fit)

	png(tf1 <- tempfile(fileext = ".png"), width=500, height=500, type="cairo")
	plot(km_fit, xlab="Days", main = paste(name, age))
	dev.off()

	txt <- base64Encode(readBin(tf1, "raw", file.info(tf1)[1, "size"]), "txt")[1]
	base64encoding <- paste("data:image/png;base64,", txt, sep="")
		
	response = list(code = "200", name = name, age = age, image = base64encoding)
	return(response)
}

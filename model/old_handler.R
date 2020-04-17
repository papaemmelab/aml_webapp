lambda_handler <- function(data) {
	start.time <- Sys.time()
	import_libraries()
	end.time <- Sys.time()
	time_1 <- end.time - start.time

	# Create Transition Matrix
	tmat_data <- transMat(x = list(c(2,6), c(3, 4), c(5), c(),c(),c()), names = c("Alive", "Alive in CR", "Alive in Relapse", "Death in CR" ,"Death in Relapse", "Death without CR"))

	start.time <- Sys.time()
	first_step_result <- first_step(tmat_data)
	end.time <- Sys.time()
	time_2 <- end.time - start.time

	clin <- with(first_step_result, clin)
	demo <- with(first_step_result, demo)
	all_gen <- with(first_step_result, all_gen)
	all_cyto <- with(first_step_result, all_cyto)
	covariates_median <- with(first_step_result, covariates_median)
	msdata <- with(first_step_result, msdata)
	cfull_proposal <- with(first_step_result, cfull_proposal)

	start.time <- Sys.time()
	user_data <- second_step(data, clin, demo, all_gen, all_cyto, covariates_median)
	end.time <- Sys.time()
	time_3 <- end.time - start.time

	start.time <- Sys.time()
	user_data_simplified <- classify_components(user_data,all_gen, all_cyto, proposal=T)
	end.time <- Sys.time()
	time_4 <- end.time - start.time

	if(user_data_simplified["NEW_favorable",]==1){
		patient_risk_classification = "favorable"
	} else if(user_data_simplified["NEW_intermediate",]==1){
		patient_risk_classification = "intermediate"
	} else if(user_data_simplified["NEW_adverse",]==1){
		patient_risk_classification = "adverse"
	}

	start.time <- Sys.time()
	ptA_serialized <- calculate_1_A(msdata, user_data_simplified, tmat_data, cfull_proposal, demo, clin, comp)
	end.time <- Sys.time()
	time_5 <- end.time - start.time

	start.time <- Sys.time()
	coefficients_list_serialized <- calculate_2(user_data_simplified)
	end.time <- Sys.time()
	time_6 <- end.time - start.time

	response = list(
		statusCode = "200",
		ptA_serialized = ptA_serialized,
		coefficients_list_serialized = coefficients_list_serialized,
		patient_risk_classification = patient_risk_classification,
		time=list(
			"1"=as.numeric(time_1, units= "secs"),
			"2"=as.numeric(time_2, units= "secs"),
			"3"=as.numeric(time_3, units= "secs"),
			"4"=as.numeric(time_4, units= "secs"),
			"5"=as.numeric(time_5, units= "secs"),
			"6"=as.numeric(time_6, units= "secs")
		)
	)

	return(response)
}

parse_inputs <- function(data) {

}

import_libraries <- function() {
	library(gridExtra)
	library(stringr)
	library(mstate)
	library(jsonlite)
	source("./code/tools.R")
	source("./code/tools_analysis.R")
	source("./code/classify_components.R")
	# library("colorspace")
}

first_step <- function(tmat_data) {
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

	# Prepare Full Model 
	# cache cfull
	# covariates <- c(demo,clin,comp[comp!="overlap"],"ITD","NEW_favorable","NEW_adverse","NEW_intermediate")
	# form <- "Surv(Tstart, Tstop, status) ~ "
	# for (co in c(covariates)){
		
	# 	for (sub in c(".1",".2",".3",".4",".5")){
	# 		form <- paste (form,paste(co,sub,sep=""),sep = " + ")
	# 	}
	# }
	# form <- paste(form,"+ strata(trans)")
	# cfull <- coxph(as.formula(form), data = msdata, method = "breslow")

	# Prepare Proposal Model
	form <- "Surv(Tstart, Tstop, status) ~ "
	for (co in expanded_proposal){
		form <- paste (form,co,sep = " + ")
	}
	form <- paste(form,"+ strata(trans)")
	cfull_proposal <- coxph(as.formula(form), data = msdata, method = "breslow")

	### Get Covariates median from msdata
	covariates_median <- sapply(msdata[,c(clin,demo)], FUN=median,)

	return(list(
		demo=demo,
		 clin=clin,
		 all_gen=all_gen,
		 all_cyto=all_cyto,
		 covariates_median=covariates_median,
		 msdata=msdata,
		#  cfull = cfull,
		 cfull_proposal=cfull_proposal)
	)
}

second_step <- function(data, clin, demo, all_gen, all_cyto, covariates_median) {
	# Empty Dataframe with Covariates : Gen, Cyto , Clin , Demo
	user_data <- data.frame(covariates = c(demo,clin,all_gen,all_cyto))
	user_data$value <- "Not specified"
	rownames(user_data) <- user_data$covariates
	user_data$covariates <- NULL

	# User specifies the Covariates
	# change_covariates <- list(age=80,NPM1=1,ITD=1)
	change_covariates <- data
	user_data[names(change_covariates),"value"] <- as.vector(unlist(change_covariates))

	# Handle Not Specified Values 
	# For mutations ,I assume that not specified corresponds to not mutated
	user_data[user_data$value=="Not specified" & rownames(user_data) %in% c(all_gen,all_cyto) ,"value"] <- 0
	user_data[user_data$value=="Not specified" & rownames(user_data) %in% c(clin,demo) ,"value"] <- covariates_median[rownames(user_data)[user_data$value=="Not specified"]]
	user_data$value <- as.numeric(user_data$value)  ### make sure values are numeric!

	return(user_data)
}

calculate_1_A <- function(msdata, user_data_simplified, tmat_data, cfull_proposal, demo, clin, comp) {
	covariates <- c(demo,clin,comp,"ITD","NEW_favorable","NEW_intermediate","NEW_adverse")
	characteristics <- rownames(user_data_simplified[c(comp,"ITD","age"),,F][which(user_data_simplified[c(comp,"ITD","age"),"value"]>0),,F])

	tmp_data <- rbind(msdata,rep( NA, ncol( msdata ) ))
	tmp_data[nrow(tmp_data),covariates] <- as.numeric(user_data_simplified[covariates,])
	patA <- tmp_data[rep(nrow(tmp_data),each=5),covariates]
	patA$trans <- 1:5
	attr(patA, "trans") <- tmat_data

	patA <- expand.covs(patA, covariates, longnames = FALSE)
	patA$strata <- patA$trans
	msfA <- msfit(cfull_proposal, patA, trans = tmat_data)

	ptA <- probtrans(msfA, predt = 0)

	ptA_serialized <- toJSON(ptA[[1]])
	return(ptA_serialized)
}

calculate_2 <- function(user_data_simplified) {
	# coef_data <- data.frame(summary(cfull)$coefficients) # cache cfull
	coef_data <- read.csv("./data/cfull.csv", row.names=1)

	coefficients_list <- list()
	for (trans in c(".1",".2",".3",".4",".5")){
		l <- coef_data[endsWith(rownames(coef_data),trans),]
		rownames(l) <- gsub('.{0,2}$', '', rownames(l))

		k <- merge(l, user_data_simplified, by=0)
		k["BetaZ"] <- k$coef * k$value
		# k <- k %>%slice(match(covariates, Row.names))
		k <- k[(k$BetaZ!=0 & !is.na(k$BetaZ)),]
		k$Row.names <- str_remove(k$Row.names,"full_component_")
		k <- k[order(k["BetaZ"],decreasing=T),]
		
		coefficients_list[[trans]] <- k
	}

	coefficients_list_serialized <- toJSON(coefficients_list)
	return(coefficients_list_serialized)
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

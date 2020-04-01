lambda_handler <- function(name, age) {
	import_libraries()
	# Create Transition Matrix
	tmat_data <- transMat(x = list(c(2,6), c(3, 4), c(5), c(),c(),c()), names = c("Alive", "Alive in CR", "Alive in Relapse", "Death in CR" ,"Death in Relapse", "Death without CR"))

	first_step_result <- first_step(tmat_data)
	clin <- with(first_step_result, clin)
	demo <- with(first_step_result, demo)
	all_gen <- with(first_step_result, all_gen)
	all_cyto <- with(first_step_result, all_cyto)
	covariates_median <- with(first_step_result, covariates_median)
	msdata <- with(first_step_result, msdata)
	cfull_proposal <- with(first_step_result, cfull_proposal)
	cfull <- with(first_step_result, cfull)

	user_data <- second_step(clin, demo, all_gen, all_cyto, covariates_median)

	user_data_simplified <- classify_components(user_data,all_gen, all_cyto, proposal=T)

	if(user_data_simplified["NEW_favorable",]==1){
		patient_risk_classification = "favorable"
	} else if(user_data_simplified["NEW_intermediate",]==1){
		patient_risk_classification = "intermediate"
	} else if(user_data_simplified["NEW_adverse",]==1){
		patient_risk_classification = "adverse"
	}

	ptA_serialized <- plot_1_A(msdata, user_data_simplified, tmat_data, cfull_proposal, demo, clin, comp)

	coefficients_list_serialized <- plot_2(cfull, user_data_simplified)

	response = list(
		code = "200",
		name = name,
		age = age,
		ptA_serialized = ptA_serialized,
		coefficients_list_serialized = coefficients_list_serialized,
		patient_risk_classification = patient_risk_classification
	)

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
	covariates <- c(demo,clin,comp[comp!="overlap"],"ITD","NEW_favorable","NEW_adverse","NEW_intermediate")
	form <- "Surv(Tstart, Tstop, status) ~ "
	for (co in c(covariates)){
		
		for (sub in c(".1",".2",".3",".4",".5")){
			form <- paste (form,paste(co,sub,sep=""),sep = " + ")
		}
	}
	form <- paste(form,"+ strata(trans)")
	cfull <- coxph(as.formula(form), data = msdata, method = "breslow")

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
		 cfull = cfull,
		 cfull_proposal=cfull_proposal)
	)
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

plot_1_A <- function(msdata, user_data_simplified, tmat_data, cfull_proposal, demo, clin, comp) {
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
	

	#Plots
	# set_notebook_plot_size(30,8)
	# par(mfrow=c(1,2))


	# ord <- c(1,2,3,4,5,6)

	# title_str1<- ifelse("age" %in% characteristics,paste("Patient ","-year-old and with",sep=as.character(user_data_simplified["age","value"])),"Patient with")
	# title_str2 <- toString(str_remove(characteristics[characteristics %in% c(comp,"ITD")],"full_component_"))
	# title_str <- paste(title_str1 , title_str2)

	# for (i in 1:2){
	# 	p[i] <- recordPlot()
	# 	plot(ptA,from=i, ord = c(1,2,3,4,5,6), main = title_str,cex.main=1.7,
	# 	las = 1, xlab = ifelse(i==1,"Years from Diagnosis","Years from CR"), xlim = c(0, 10),cex.axis=2,cex=2,cex.main=3,cex.lab=2.4,
	# 	type = "filled",ylab="", col = statecols[ord],lty=c(2,2,2,2,2,2),lwd=c(1,1,1,4,4,4,1,1,1))
	# }

	ptA_serialized <- toJSON(ptA[[1]])
	return(ptA_serialized)
}

plot_2 <- function(cfull, user_data_simplified) {
	coef_data <- data.frame(summary(cfull)$coefficients)
	coefficients_list <- list()
	for (trans in c(".1",".2",".3",".4",".5")){
		l <- coef_data[endsWith(rownames(coef_data),trans),]
		rownames(l) <- gsub('.{0,2}$', '', rownames(l))

		k <- merge(l,user_data_simplified,by=0)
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

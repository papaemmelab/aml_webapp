lambda_handler <- function(name, age) {
	import_libraries()

	return(paste(name, age))
}


import_libraries <- function() {
	library(gridExtra)
	library(stringr)
	library(mstate)
	source("./code/tools.R")
	source("./code/tools_analysis.R")
	# library("colorspace")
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

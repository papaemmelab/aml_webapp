lambda_handler <- function(name, age) {
	base64 <- plot_and_serialize(name, age)
	return(base64)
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

lambda_handler <- function(name) {
	base64 <- plot_and_serialize(name)
	return(base64)
}

plot_and_serialize <- function(name) {

	library(RCurl)
	library(survival)
	
	data(veter)

	km_fit <- survfit(Surv(time, status) ~ 1, data=veteran)
	print(km_fit)

	png(tf1 <- tempfile(fileext = ".png"), width=500, height=500, type="cairo")
	plot(km_fit, xlab="Days", main = 'Test Kaplan Meyer Plot')
	dev.off()

	txt <- base64Encode(readBin(tf1, "raw", file.info(tf1)[1, "size"]), "txt")[1]
	base64encoding <- paste("data:image/png;base64,", txt, sep="")

	return(base64encoding)
}

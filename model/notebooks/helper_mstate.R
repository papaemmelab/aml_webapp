prep_probtrans_df <- function(obj,
                              from,
                              ord,
                              state_names,
                              conf.type = "log",
                              conf.int = 0.95) {
  
  # For R cmd check
  . <- state_num <- state <- se_state <- prob <- se <- cum_probs <-  NULL
  
  # Read in probtrans object
  df <- data.table::data.table(obj[[from]])
  
  # Subset states with at least one non zero probability
  zero_prob_cols <- apply(df, 2, function(col) !all(col == 0))
  
  # Condition pstate cols
  pstate_cols <- grepl(x = names(df), pattern = "pstate|time")
  condition_pstate <- zero_prob_cols & pstate_cols  

  # Prepare 
  df_pstate <- data.table::melt.data.table(
    data = df[time != Inf, .SD, .SDcols = condition_pstate],
    id.vars = "time",
    variable.name = "state",
    value.name = "prob"
  ) 
  df_pstate[, state_num := as.numeric(gsub(x = state, pattern = "pstate", replacement = ""))]
  df_long <- df_pstate
  #df_long[, ':=' (CI_low = NA, CI_upp = NA)]
  
  # Check if standard errors were computed (only time)
  se_cols <- grepl(x = names(df), pattern = "se|time")
  if (sum(se_cols) > 1) {
    condition_se <- zero_prob_cols & se_cols
    
    # Se's long
    df_se <- data.table::melt.data.table(
      data = df[time != Inf, .SD, .SDcols = condition_se],
      id.vars = "time",
      variable.name = "se_state",
      value.name = "se"
    ) 
    df_se[, state_num := as.numeric(gsub(x = se_state, pattern = "se", replacement = ""))]
    
    # Put se's and pstates together
    df_long <- data.table::merge.data.table(
      x = df_pstate, 
      y = df_se, 
      by = c("time", "state_num")
    )
    
    # Add CI for probabilities, do this on log
    df_long[, ':=' (
      CI_low = make_prob_confint(prob, se, conf.type, conf.int, bound = "low"),
      CI_upp = make_prob_confint(prob, se, conf.type, conf.int, bound = "upp")
    )]  #, by = .(time, state)] %>% 
  }
  
  # Order and label factor with state names
  df_long[, state := factor(
    x = state_num, 
    levels = ord, 
    labels = state_names[ord]
  )]
  
  data.table::setorder(df_long, time, state)
  df_long[, cum_probs := cumsum(prob), by = time]
  
  # Compute upper and lower bounds of ribbons
  df_long[, ':=' (
    low = c(0, cum_probs[-length(cum_probs)]),
    upp = c(cum_probs[-length(cum_probs)], 1)
  ), by = time] 
  
  # Df with steps for ribbon
  df_steps <- rbind(df_long, df_long) 
  data.table::setorder(df_steps, time)
    
  # Shift time by 1, creating steps, equi to dplyr::lead(time, n = 1)
  df_steps[, time := data.table::shift(
    x = time, 
    fill = NA, 
    n = 1, 
    type = "lead"
  ), by = state] 
 
  return(df_steps[!is.na(time)]) 
}


make_labelled_plot <- function(df_steps,
                               state_names,
                               xlim,
                               cex,
                               lwd) {
  
  # For R cmd check
  . <- state <- low <- upp <- mean_cprob <- label <- NULL
  
  # Max follow-up, depends on xlim
  time_vec <- df_steps[df_steps$time <= xlim[2], ]$time
  max_t <- time_vec[length(time_vec)]

  # Prep labels - at end of follow-up
  df_labels <- df_steps[, ':=' (
    label = ifelse(time == max_t, as.character(state), NA_character_),
    mean_cprob = (low + upp) / 2
  )]  
  
  # Begin plots
  p <- ggplot2::ggplot(
    data = df_labels[time <= max_t, .SD[-.N], by = state],
    ggplot2::aes(time, mean_cprob)
  ) + 
    ggplot2::geom_ribbon(
      ggplot2::aes(ymin = low, ymax = upp, fill = state),
      col = "black", size = lwd
    ) +
    ggplot2::geom_text(
      ggplot2::aes(label = label, x = time), 
      na.rm = T,
      hjust = 1, 
      size = cex
    ) 
    
  return(p)cc 
}


make_prob_confint <- function(prob, 
                              se, 
                              conf.type = "log",
                              conf.int = 0.95, 
                              bound) {
  # Get critical value
  if (!is.null(conf.int)) {
    crit <- qnorm((1 - conf.int) / 2, lower.tail = FALSE)
  }

  if (conf.type == "log") {
    low <- exp(log(prob) - crit * se / prob)
    upp <-  exp(log(prob) + crit * se / prob)
      
  } else if (conf.type == "plain") {
    low <- prob - crit * se
    upp <- prob + crit * se
    
  } else {
    low <- prob
    upp <- prob
  }
  
  # Check no vals above 1 or below zero
  low <- ifelse(low < 0, 0, low)
  upp <- ifelse(upp > 1, 1, upp)
  
  # Return upper of lower bound
  if (bound == "upp") {
    return(upp) 
  } else return(low)
}
                          
                          
plot_probtrans_Conf_Interval <- function(probtrans_patient,colors,ord,
                                         from=1,xlim=c(0,10),ylim=c(0, 1),conf.int=0.95,conf.type="log",col_ribb="grey70",
                                        xlab="Time",ylab="Probability",main=""){
    x <- probtrans_patient

    low <- upp <- state <- prob <- CI_low <- CI_upp <- NULL

    # Get names of states and state numbers

    state_names <- dimnames(x$trans)[[1]]


    # Check stacking order
    ord <- 1:length(state_names)
    cex <- 8
    lwd <- 0.5


    # Create copy of pb object so original is NOT affected by references updating
    pb_copy <- data.table::copy(x)

    # Prepare dataframe 
    df_steps <- prep_probtrans_df(
    obj = pb_copy,
    from = from,
    ord = ord, 
    state_names = state_names,
    conf.int = conf.int,
    conf.type = conf.type
    )


    . <- state <- low <- upp <- mean_cprob <- label <- NULL

    # Max follow-up, depends on xlim
    time_vec <- df_steps[df_steps$time <= xlim[2], ]$time
    max_t <- time_vec[length(time_vec)]

    # Prep labels - at end of follow-up
    df_labels <- df_steps[, ':=' (
    label = ifelse(time == max_t, as.character(state), NA_character_),
    mean_cprob = (low + upp) / 2
    )] 

    tmp <- df_labels[time <= max_t, .SD[-.N], by = state]
    crit <- qnorm((1 - 0.95) / 2, lower.tail = FALSE)

    tmp$CI_low_bis <- exp(log(tmp$upp) - crit * tmp$se / tmp$upp)
    tmp$CI_upp_bis <- exp(log(tmp$upp) + crit * tmp$se / tmp$upp)

    tmp[tmp$CI_upp_bis>1,"CI_upp_bis"] <- 1
    tmp[tmp$CI_low_bis<0,"CI_low_bis"] <- 0

#     # Remove Conf Interval for last line (when from = 1)
# #     tmp[tmp$state=="Death without CR","CI_low_bis"] <- 10 # more than 1 so that code do not account for it
#     tmp[tmp$state=="Death without CR","CI_upp_bis"] <- 1 # more than 1 so that code do not account for it
    
#     # Remove Conf Interval for last line (when from = 2)
#     if(from==2){
#         tmp[tmp$state=="Death in Relapse","CI_low_bis"] <- 10 # more than 1 so that code do not account for it
#         tmp[tmp$state=="Death in Relapse","CI_upp_bis"] <- 10 # more than 1 so that code do not account for it
#     }
    p <- ggplot(
        data = tmp,aes(time, mean_cprob)
      ) + geom_ribbon(aes(ymin = low, ymax = upp, fill = state),
          col = "black", size = lwd
        ) +geom_text(aes(label = label, x = time), 
          na.rm = T,
          hjust = 1, 
          size = cex)+
    geom_ribbon(aes(x=time,ymin = CI_low_bis, ymax = CI_upp_bis,group=state), 
            alpha = 0.8, 
            fill = col_ribb,
            col = NA,
            na.rm = TRUE
          )+scale_fill_manual(values = colors) +
      ylab(ylab) +
      xlab(xlab) +
      coord_cartesian(expand = 0, ylim = ylim) +
      theme(legend.position = "none")+
    theme(axis.text=element_text(size=20),
            axis.title=element_text(size=20,face="bold"),
         plot.title=element_text(size=25,face="bold",hjust = 0.5))+
    ggtitle(main)
    return(p)
}
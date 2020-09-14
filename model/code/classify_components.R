#### VIP : Don't forget to add the rules for additions, DNMT3A IDH ,WT1 and splicing 1
classify_components <- function(user_data, all_gen, all_cyto, keep=c(demo,clin,comp,"ITD"),proposal=T){
    factors <- c("ZRSR2","U2AF1_p.S34","U2AF1_p.Q157","SRSF2","SF3B1","ASXL1","STAG2","BCOR","RUNX1","EZH2","MLL","PHF6","SF1","NF1","CUX1","SETBP1")
    
    user_data["full_component_t_15_17","value"] <- ifelse(user_data["t_15_17","value"]==1,1,0)
    
    user_data["full_component_inv_16","value"] <- ifelse(user_data["inv_16","value"]==1,1,0)
    
    user_data["full_component_t_8_21","value"] <- ifelse(user_data["t_8_21","value"]==1,1,0) 
    
    user_data["full_component_t_11","value"] <- ifelse((user_data["t_v_11","value"]==1 | user_data["t_9_11","value"]==1),1,0)   
    
    user_data["full_component_t_6_9","value"] <- ifelse(user_data["t_6_9","value"]==1,1,0) 
    
    user_data["full_component_inv_3","value"] <- ifelse(user_data["inv_3","value"]==1,1,0)
    
    user_data["full_component_additions","value"] <- ifelse((user_data["add_8","value"]==1 | user_data["add_11","value"]==1 |
                                                             user_data["add_13","value"]==1 | user_data["add_21","value"]==1 |
                                                             user_data["add_22","value"]==1),1,0)
    
    user_data["full_component_TP53_complex","value"] <- ifelse((user_data["TP53","value"]==1 | user_data["complex","value"]==1) ,1,0)
    
    user_data["full_component_NPM1","value"] <- ifelse(user_data["NPM1","value"]==1,1,0) 
    
    user_data["full_component_CEBPA_bi","value"] <- ifelse(user_data["CEBPA_bi","value"]==1,1,0) 
    
    user_data["full_component_DNMT3A_IDH1_2","value"] <- ifelse((user_data["DNMT3A","value"]==1 & (user_data["IDH1","value"]==1 | user_data["IDH2_p.R140","value"]==1 | user_data["IDH2_p.R172","value"]==1)),1,0)
    
    user_data["full_component_WT1","value"] <- ifelse(user_data["WT1","value"]==1,1,0) 
    
    user_data["full_component_chr_splicing_multiple","value"] <- ifelse(sum(user_data[factors,"value"],na.rm=T)>1 ,1,0)
    
    user_data["full_component_chr_splicing_1","value"] <- ifelse(sum(user_data[factors,"value"],na.rm=T)==1,1,0)
    
    
    user_data["full_component_not_assigned","value"] <- ifelse((sum(user_data[c(all_gen,all_cyto),"value"],na.rm=T)>0 & sum(user_data[comp,"value"],na.rm=T)==0),1,0)
    
    user_data["full_component_no_events","value"] <- ifelse(sum(user_data[c(all_gen,all_cyto),"value"],na.rm=T)==0 ,1,0)
    
    # Remove exceptions when overlap
    
    user_data["full_component_additions","value"] <- ifelse(sum(user_data[c("full_component_t_15_17","full_component_inv_16",
                                                                            "full_component_t_8_21","full_component_t_11",
                                                                            "full_component_t_6_9","full_component_inv_3",
                                                                           "full_component_NPM1","full_component_CEBPA_bi"),
                                                                          "value"],na.rm=T)>=1,0,user_data["full_component_additions","value"])
    
    user_data["full_component_additions","value"] <- ifelse(user_data["full_component_TP53_complex","value"]==1 & 
                                                            (sum(user_data[c("del_7","del_17","del_5","del_9","del_13","del_20","del_18","del_16","del_12","del_3","minusy"),"value"],na.rm=T)>=1) ,0,user_data["full_component_additions","value"])
    
    
    user_data["full_component_WT1","value"] <- ifelse(sum(user_data[c("full_component_t_15_17","full_component_inv_16",
                                                                      "full_component_t_8_21","full_component_t_11",
                                                                      "full_component_t_6_9","full_component_inv_3",
                                                                      "full_component_TP53_complex", "full_component_NPM1",
                                                                      "full_component_CEBPA_bi"),"value"],na.rm=T)>=1,0,user_data["full_component_WT1","value"])
    
    user_data["full_component_chr_splicing_1","value"] <- ifelse(sum(user_data[c("full_component_t_15_17","full_component_inv_16",
                                                                                 "full_component_t_8_21","full_component_t_11",
                                                                                 "full_component_t_6_9","full_component_inv_3",
                                                                                 "full_component_TP53_complex","full_component_NPM1",
                                                                                 "full_component_CEBPA_bi"),"value"],na.rm=T)>=1,0,
                                                                                 user_data["full_component_chr_splicing_1","value"])
    
    # Add DNMT3A and TET2 rule for chr spl mult and chr spl 1 :
    
    user_data["full_component_chr_splicing_multiple","value"] <- ifelse(user_data["full_component_chr_splicing_1","value"]==1 &
                                                                 (user_data["DNMT3A","value"]==1 | user_data["TET2","value"]==1 ),1,
                                                                        user_data["full_component_chr_splicing_multiple","value"])
    
    user_data["full_component_chr_splicing_1","value"] <- ifelse(user_data["full_component_chr_splicing_1","value"]==1 &
                                                                 (user_data["DNMT3A","value"]==1 | user_data["TET2","value"]==1 ),0,
                                                                        user_data["full_component_chr_splicing_1","value"])
    
    user_data["full_component_DNMT3A_IDH1_2","value"] <- ifelse(sum(user_data[comp,"value"],na.rm=T) >1 ,0,user_data["full_component_DNMT3A_IDH1_2","value"])
    
    user_data["overlap","value"] <- ifelse(sum(user_data[comp,"value"],na.rm=T) >1 ,1,0)
    
    
    if (proposal==T){
        
        user_data[c("NEW_favorable","NEW_intermediate","NEW_adverse"),"value"] <- 0
        
        
        user_data["NEW_favorable","value"] <- ifelse((sum(user_data[c("full_component_NPM1","full_component_inv_16","full_component_t_8_21","full_component_t_15_17"),"value"],na.rm=T)>=1),1,0)
        
        user_data["NEW_intermediate","value"] <- ifelse(((user_data["full_component_chr_splicing_1","value"]==1 | user_data["full_component_t_6_9","value"]==1 |
                                                          user_data["full_component_DNMT3A_IDH1_2","value"]==1) &  user_data["NEW_favorable","value"]==0) ,1,0 )

        user_data["NEW_adverse","value"] <- ifelse(((user_data["full_component_chr_splicing_multiple","value"]==1 |
                                                     user_data["full_component_TP53_complex","value"]==1 | user_data["full_component_inv_3","value"]==1) &
                                                    (user_data["NEW_favorable","value"]==0 & user_data["NEW_intermediate","value"]==0)) ,1,0)
        
        user_data["NEW_intermediate","value"] <- ifelse(((user_data["full_component_additions","value"]==1 | user_data["full_component_t_11","value"]==1 |
                                                         user_data["full_component_WT1","value"]==1 | user_data["full_component_not_assigned","value"]==1) &
                                                         (user_data["NEW_favorable","value"]==0 & user_data["NEW_adverse","value"]==0)),1,user_data["NEW_intermediate","value"])
        
        user_data["NEW_favorable","value"] <- ifelse((user_data["full_component_CEBPA_bi","value"]==1 | user_data["full_component_no_events","value"]==1) &
                                                     user_data["NEW_intermediate","value"]==0 & user_data["NEW_adverse","value"]==0,1,user_data["NEW_favorable","value"])
     
        

        #order is important! adverse . then intermediate otherwise we . overlap
        
        user_data["NEW_adverse","value"] <- ifelse(user_data["NEW_intermediate","value"]==1 & user_data["ITD","value"]==1 ,1,user_data["NEW_adverse","value"] )
        user_data["NEW_intermediate","value"] <- ifelse(user_data["NEW_intermediate","value"]==1 & user_data["ITD","value"]==1 ,0,user_data["NEW_intermediate","value"])
        
        user_data["NEW_intermediate","value"] <- ifelse(user_data["NEW_favorable","value"]==1 & user_data["ITD","value"]==1 ,1,user_data["NEW_intermediate","value"] )
        user_data["NEW_favorable","value"] <- ifelse(user_data["NEW_favorable","value"]==1 & user_data["ITD","value"]==1 ,0,user_data["NEW_favorable","value"])

        return(user_data[c(keep,"NEW_favorable","NEW_intermediate","NEW_adverse"),,drop=F])
        
    }else{
        return(user_data[keep,,drop=F])
        }

}
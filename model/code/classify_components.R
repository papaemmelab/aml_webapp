#### VIP : Don't forget to add the rules for Trisomiies, DNMT3A IDH ,WT1 and splicing 1
classify_components <- function(user_data, all_gen, all_cyto, demo, clin, comp, proposal=T){
    keep=c(demo,clin,comp,"ITD")
    factors <- c("ZRSR2","U2AF1_p.S34","U2AF1_p.Q157","SRSF2","SF3B1","ASXL1","STAG2","BCOR","RUNX1","EZH2","MLL","PHF6","SF1","NF1","CUX1","SETBP1")
    
    layer1 <- c("full_component_t_15_17","full_component_inv_16","full_component_t_8_21",
           "full_component_t_11","full_component_t_6_9","full_component_inv_3",
           "full_component_NPM1","full_component_CEBPA_bi","full_component_TP53_complex",
           "full_component_sAML2")
    
    user_data["full_component_t_15_17","value"] <- ifelse(user_data["t_15_17","value"]==1,1,0)
    
    user_data["full_component_inv_16","value"] <- ifelse(user_data["inv_16","value"]==1,1,0)
    
    user_data["full_component_t_8_21","value"] <- ifelse(user_data["t_8_21","value"]==1,1,0) 
    
    user_data["full_component_t_11","value"] <- ifelse((user_data["t_v_11","value"]==1 | user_data["t_9_11","value"]==1),1,0)   
    
    user_data["full_component_t_6_9","value"] <- ifelse(user_data["t_6_9","value"]==1,1,0) 
    
    user_data["full_component_inv_3","value"] <- ifelse(user_data["inv_3","value"]==1,1,0)
    
    user_data["full_component_NPM1","value"] <- ifelse(user_data["NPM1","value"]==1,1,0) 
    
    user_data["full_component_CEBPA_bi","value"] <- ifelse(user_data["CEBPA_bi","value"]==1,1,0)
    
#     user_data["full_component_Trisomies","value"] <- ifelse((user_data["add_8","value"]==1 | user_data["add_11","value"]==1 |
#                                                              user_data["add_13","value"]==1 | user_data["add_21","value"]==1 |
#                                                              user_data["add_22","value"]==1),1,0)
    
    user_data["full_component_TP53_complex","value"] <- ifelse((user_data["TP53","value"]==1 | user_data["complex","value"]==1) ,1,0)
    
 # Remove from TP53-complex the ones that are complex, no TP53 and no deletions.
# get names of TP53 complex without TP53 and no deletions so that we move them later to Trisomies
    
    num_deletions <- sum(user_data[c(grep("minus",rownames(user_data)),grep("del_",rownames(user_data))),"value"])
    no_deletions_for_complex_no_TP53 <- ifelse((user_data["TP53","value"]==0 & user_data["complex","value"]==1 & num_deletions==0),T,F)
                         
    user_data["full_component_TP53_complex","value"] <- ifelse((user_data["TP53","value"]==0 & user_data["complex","value"]==1  &  num_deletions==0) ,0,user_data["full_component_TP53_complex","value"]) 
                         
# Layer 2
                         
    user_data["full_component_sAML2","value"] <- ifelse(sum(user_data[factors,"value"],na.rm=T)>1 ,1,0)  
                         
    user_data["full_component_sAML1","value"] <- ifelse(sum(user_data[factors,"value"],na.rm=T)==1 & sum(user_data[layer1,"value"])==0 ,1,0)

    user_data["full_component_sAML2","value"] <- ifelse(user_data["full_component_sAML1","value"]==1 &
                                                                 (user_data["DNMT3A","value"]==1 | user_data["TET2","value"]==1 ),1,
                                                                        user_data["full_component_sAML2","value"])
    
    user_data["full_component_sAML1","value"] <- ifelse(user_data["full_component_sAML1","value"]==1 &
                                                                 (user_data["DNMT3A","value"]==1 | user_data["TET2","value"]==1 ),0,
                                                                        user_data["full_component_sAML1","value"])
     
    user_data["full_component_WT1","value"] <- ifelse( sum(user_data[c(layer1,"full_component_sAML1"),"value"])==0 & user_data["WT1","value"]==1,1,0)                                          
                                             
##### Special rules Trisomies######
    # 1) one of main Trisomies (+8,+11,+13,+21,+22) and did not belong to other components
    user_data["full_component_Trisomies","value"] <- ifelse(sum(user_data[c(layer1,"full_component_sAML1","full_component_WT1"),"value"])==0  & (user_data["add_8","value"]==1 | user_data["add_11","value"]==1 |
                                                             user_data["add_13","value"]==1 | user_data["add_21","value"]==1 |
                                                             user_data["add_22","value"]==1),1,0)

    # 2) Add in Trisomies the ones that are complex, no TP53 and no deletions i.e 
    
    user_data["full_component_Trisomies","value"] <- ifelse(no_deletions_for_complex_no_TP53,1,user_data["full_component_Trisomies","value"])

# 3) Finally, remove previous overlaps
                                             
    user_data["full_component_Trisomies","value"] <- ifelse(sum(user_data[c(layer1,"full_component_sAML1","full_component_WT1"),"value"])>0,0,user_data["full_component_Trisomies","value"])



    user_data["full_component_DNMT3A_IDH1_2","value"] <- ifelse((user_data["DNMT3A","value"]==1 & (user_data["IDH1","value"]==1 | user_data["IDH2_p.R140","value"]==1 | user_data["IDH2_p.R172","value"]==1)) &
                                                                sum(user_data[c(layer1,"full_component_sAML1","full_component_WT1","full_component_Trisomies"),"value"])==0,1,0)
    
    
    
# Layer 3
    
    
    
    
    user_data["full_component_mNOS","value"] <- ifelse((sum(user_data[c(all_gen,all_cyto),"value"],na.rm=T)>0 & sum(user_data[comp,"value"],na.rm=T)==0),1,0)
    
    user_data["full_component_no_events","value"] <- ifelse(sum(user_data[c(all_gen,all_cyto),"value"],na.rm=T)==0 ,1,0)
    

    
    user_data["overlap","value"] <- ifelse(sum(user_data[comp,"value"],na.rm=T) >1 ,1,0)
    
    
    
    
    # Get princ comp for the risk proposal
    
    comp_order <- c("full_component_NPM1","full_component_inv_16","full_component_t_8_21","full_component_t_15_17","full_component_TP53_complex","full_component_inv_3","full_component_t_11","full_component_t_6_9",
                      "full_component_sAML1","full_component_sAML2","full_component_CEBPA_bi",
                    "full_component_WT1",
                    "full_component_DNMT3A_IDH1_2",
                    "full_component_Trisomies",
              "full_component_mNOS","full_component_no_events")

    princ_comp <- comp_order[which(user_data[comp_order,"value"]==1)][1]
    
    if (proposal==T){
        
        user_data[c("NEW_favorable","NEW_intermediate","NEW_adverse"),"value"] <- 0
        
        user_data["NEW_favorable","value"] <- ifelse(princ_comp %in% c("full_component_NPM1" , "full_component_inv_16" ,  "full_component_t_8_21" ,  "full_component_t_15_17",
         "full_component_CEBPA_bi",  "full_component_no_events"),1,0)
        
        user_data["NEW_intermediate","value"] <- ifelse(princ_comp %in% c( "full_component_sAML1" , "full_component_t_6_9" , "full_component_DNMT3A_IDH1_2" , 
          "full_component_Trisomies" ,  "full_component_t_11" ,  "full_component_WT1" , "full_component_mNOS"),1,0)
        
        user_data["NEW_adverse","value"] <- ifelse(princ_comp %in% c( "full_component_sAML2" , "full_component_TP53_complex" , "full_component_inv_3"==1),1,0)
        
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


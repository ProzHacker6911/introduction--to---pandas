import pandas as pd
import numpy as np
exam_data={"name":["rohan","steve","alex","john","jame","jack","brine","saif","name","name0"],
           "score":[12.5,9,16.5,np.nan,9,20,14.5,np.nan,8,19],
           "attempts":[1,2,1,2,1,3,3,2,1,1],
           "qualify":["yes","no","yes","no","yes","no","yes","no","yes","no"]}
lable=["s1","s2","s3","s4","s5","s6","s7","s8","s9","s10"]
df=pd.DataFrame(exam_data,index=lable)
print(df)
print(df.info())
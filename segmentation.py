import pandas as pd
import numpy as np

conv = pd.read_csv('conversion.csv')

age_analisis = conv.groupby('age').agg(
    impressions = ('Impressions','sum'),
    clicks = ('Clicks','sum'),
    spent = ('Spent','sum'),
    interest = ('Total_Conversion','sum'),
    purchase = ('Approved_Conversion','sum')
    ).reset_index()

age_analisis['CTR'] = age_analisis['clicks']/age_analisis['impressions']*100

age_analisis['CPC'] = age_analisis['spent']/age_analisis['clicks']

age_analisis['CR_interes'] = age_analisis['interest']/age_analisis['clicks']*100

age_analisis['CR_pur'] = age_analisis['purchase']/age_analisis['clicks']*100

age_analisis['CPA'] = age_analisis['spent']/age_analisis['purchase']

age_analisis['cost_f_int'] = age_analisis['spent']/age_analisis['interest']

age_analisis = age_analisis.round(2)

#print("segmentetion by gender")
#pd.set_option('display.max_columns', None)
#print(age_analisis[['age','purchase']].sort_values('purchase',ascending=False))
##print(age_analisis[['age','CR_interes']].sort_values('CR_interes',ascending=False))
#print(age_analisis[['age','CPC']].sort_values('CPC',ascending=False))
#print(age_analisis[['age','CR_pur']].sort_values('CR_pur',ascending=False))
#print(age_analisis[['age','CPA']].sort_values('CPA'))
#print(age_analisis[['age','spent']].sort_values('spent'))

gener_analisis = conv.groupby('gender').agg(
    impressions = ('Impressions','sum'),
    clicks = ('Clicks','sum'),
    spent = ('Spent','sum'),
    interest = ('Total_Conversion','sum'),
    purchase = ('Approved_Conversion','sum')
    ).reset_index()

gener_analisis['CTR'] = gener_analisis['clicks']/gener_analisis['impressions']*100

gener_analisis['CPC'] = gener_analisis['spent']/gener_analisis['clicks']

gener_analisis['CR_interes'] = gener_analisis['interest']/gener_analisis['clicks']*100

gener_analisis['CR_pur'] = gener_analisis['purchase']/gener_analisis['clicks']*100

gener_analisis['CPA'] = gener_analisis['spent']/gener_analisis['purchase']

gener_analisis['cost_f_int'] = gener_analisis['spent']/gener_analisis['interest']

gener_analisis = gener_analisis.round(2)

#print("segmentetion by gender")
#pd.set_option('display.max_columns', None)
#print(gener_analisis[['gender','CTR']].sort_values('CTR',ascending=False))
##print(gener_analisis[['gender','purchase']].sort_values('purchase',ascending=False))
#print(gener_analisis[['gender','CPC']].sort_values('CPC',ascending=False))
##print(gener_analisis[['gender','CR_interes']].sort_values('CR_interes',ascending=False))
#print(gener_analisis[['gender','CR_pur']].sort_values('CR_pur',ascending=False))
#print(gener_analisis[['gender','CPA']].sort_values('CPA'))
#print(gener_analisis[['gender','cost_f_int']].sort_values('cost_f_int'))

interes_analisis = conv.groupby('interest').agg(
    impressions = ('Impressions','sum'),
    clicks = ('Clicks','sum'),
    spent = ('Spent','sum'),
    interest_conv = ('Total_Conversion','sum'),
    purchase = ('Approved_Conversion','sum')
    ).reset_index()

interes_analisis['CTR'] = interes_analisis['clicks']/interes_analisis['impressions']*100

interes_analisis['CPC'] = interes_analisis['spent']/interes_analisis['clicks']

interes_analisis['CR_interes'] = interes_analisis['interest_conv']/interes_analisis['clicks']*100

interes_analisis['CR_pur'] = interes_analisis['purchase']/interes_analisis['clicks']*100

interes_analisis['CPA'] = interes_analisis['spent']/interes_analisis['purchase']

interes_analisis['cost_f_int'] = interes_analisis['spent']/interes_analisis['interest_conv']

interest_analisis = interes_analisis.round(2)

#print("segmentetion by interest")
#print(interes_analisis[['interest','purchase']].sort_values('purchase',ascending=False).head(10))
##print(interes_analisis[['interest','CR_interes']].sort_values('CR_interes',ascending=False).head(15))
##print(interes_analisis[['interest','CR_pur']].sort_values('CR_pur',ascending=False).head(15))
#print(interes_analisis[['interest','CPA']].sort_values('CPA').head(10))
#print(interes_analisis[['interest','cost_f_int']].sort_values('cost_f_int').head(15))

segment_analisis = conv.groupby(['xyz_campaign_id','age','gender','interest']).agg(
    impressions = ('Impressions','sum'),
    clicks = ('Clicks','sum'),
    spent = ('Spent','sum'),
    interes = ('Total_Conversion','sum'),
    purchase = ('Approved_Conversion','sum')
    ).reset_index()

segment_analisis['CTR'] = segment_analisis['clicks']/segment_analisis['impressions']*100

segment_analisis['CPC'] = segment_analisis['spent']/segment_analisis['clicks'].replace(0, np.nan)

segment_analisis['CR_interes'] = segment_analisis['interest']/segment_analisis['clicks'].replace(0, np.nan)*100

segment_analisis['CR_pur'] = segment_analisis['purchase']/segment_analisis['clicks'].replace(0, np.nan)*100

segment_analisis['CPA'] = np.where(segment_analisis['purchase'] > 0,
                     segment_analisis['spent']/segment_analisis['purchase'],np.nan)
 
segment_analisis['cost_f_int'] = segment_analisis['spent']/segment_analisis['interest']

segment_analisis = segment_analisis.round(2)

reliable_segments = segment_analisis.query('purchase >= 10')

#print("segmentetion by xyz_campaign_id,age,gender,interest,CTR")
#print("CTR")
#print(reliable_segments[['xyz_campaign_id','age','gender','interest','CTR']].sort_values('CTR',ascending=False).head(10))
#print("CPA")
#print(reliable_segments[['xyz_campaign_id','age','gender','interest','CPA']].sort_values('CPA').head(10))
#print("purchase")
#print(reliable_segments[['xyz_campaign_id','age','gender','interest','CPA','purchase']]
#      .sort_values('purchase',ascending = False).head(10))
#print("CR_pur")
#print(reliable_segments[['xyz_campaign_id','age','gender','interest','CR_pur']].sort_values('CR_pur',ascending=False).head(10))







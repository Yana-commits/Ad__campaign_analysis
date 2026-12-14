import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

conv = pd.read_csv('conversion.csv')

impressions = conv.groupby('xyz_campaign_id')['Impressions'].mean().reset_index()
#print('impressions',impressions)

conv['CTR'] = (conv['Clicks']/conv['Impressions'])*100

analize_ctr = conv.groupby('xyz_campaign_id')[['Clicks','Impressions']].sum().reset_index()
analize_ctr['CTR'] = (analize_ctr['Clicks']/analize_ctr['Impressions'])*100
#print('CTR',analize_ctr[['xyz_campaign_id','CTR']])

conv['CPC'] = (conv['Spent']/conv['Clicks'])

analize_cpc = conv.groupby('xyz_campaign_id')[['Spent','Clicks']].sum().reset_index()
analize_cpc['CPC'] = (analize_cpc['Spent']/analize_cpc['Clicks'].replace(0, np.nan))
#print('CPC',analize_cpc[['xyz_campaign_id','CPC']])

conv['CPM'] = (conv['Spent']/conv['Impressions'])*1000

analize_cpm = conv.groupby('xyz_campaign_id')[['Spent','Impressions']].sum().reset_index()
analize_cpm['CPM'] = (analize_cpm['Spent']/analize_cpm['Impressions'])*1000
#print('CPM',analize_cpm[['xyz_campaign_id','CPM']])

conv['CR_interes'] = (conv['Total_Conversion']/conv['Clicks'].replace(0,np.nan))*100

analize_cr_i = conv.groupby('xyz_campaign_id')[['Total_Conversion','Clicks']].sum().reset_index()
analize_cr_i['CR_interes'] = (analize_cr_i['Total_Conversion']/analize_cr_i['Clicks'].replace(0, np.nan))*100
#print('CR_interes',analize_cr_i[['xyz_campaign_id','CR_interes']])

conv['CR_pur'] = (conv['Approved_Conversion']/conv['Clicks'].replace(0,np.nan))*100

analize_cr_p = conv.groupby('xyz_campaign_id')[['Approved_Conversion','Clicks']].sum().reset_index()
analize_cr_p['CR_pur'] = (analize_cr_p['Approved_Conversion']/analize_cr_p['Clicks'].replace(0, np.nan))*100
#print('CR_pur',analize_cr_p[['xyz_campaign_id','CR_pur']])

conv['cost_of_interest'] = (conv['Spent']/conv['Total_Conversion'].replace(0,np.nan))

analize_cost_int = conv.groupby('xyz_campaign_id')[['Spent','Total_Conversion']].sum().reset_index()
analize_cost_int['cost_of_interest'] = analize_cost_int['Spent']/analize_cost_int['Total_Conversion']
#print('cost_of_interest',analize_cost_int[['xyz_campaign_id','cost_of_interest']])

conv['CPA'] = (conv['Spent']/conv['Approved_Conversion'].replace(0,np.nan))

analize_cpa = conv.groupby('xyz_campaign_id')[['Spent','Approved_Conversion']].sum().reset_index()
analize_cpa['CPA'] = analize_cpa['Spent']/analize_cpa['Approved_Conversion']
#print('CPA',analize_cpa[['xyz_campaign_id','CPA']])

conv['part_f_pur'] = (conv['Approved_Conversion']/conv['Total_Conversion'].replace(0,np.nan))*100

analize_part_pur = conv.groupby('xyz_campaign_id')[['Approved_Conversion','Total_Conversion']].sum().reset_index()
analize_part_pur['part_f_pur'] = (analize_part_pur['Approved_Conversion']/analize_part_pur['Total_Conversion'])*100
#print('part_f_pur',analize_part_pur)

campaign_metrics = conv.groupby('xyz_campaign_id').agg(
    Impressions=('Impressions', 'sum'),
    Clicks=('Clicks', 'sum'),
    Spent=('Spent', 'sum')
)

campaign_metrics['CTR'] = (
    campaign_metrics['Clicks'] /
    campaign_metrics['Impressions'].replace(0, np.nan) * 100
)

campaign_metrics['CPC'] = (
    campaign_metrics['Spent'] /
    campaign_metrics['Clicks'].replace(0, np.nan)
)

campaign_metrics['CPM'] = (
    campaign_metrics['Spent'] /
    campaign_metrics['Impressions'].replace(0, np.nan) * 1000
)

#pd.set_option('display.max_columns', None)
#print(campaign_metrics)

result = (
    impressions.merge(analize_ctr[['xyz_campaign_id','CTR']], on="xyz_campaign_id", how="left")
       .merge(analize_cpc[['xyz_campaign_id','CPC']], on="xyz_campaign_id", how="left")
       .merge(analize_cpm[['xyz_campaign_id','CPM']], on="xyz_campaign_id", how="left")
       .merge(analize_cr_i[['xyz_campaign_id','CR_interes']], on="xyz_campaign_id", how="left")
       .merge(analize_cr_p[['xyz_campaign_id','CR_pur']], on="xyz_campaign_id", how="left")
       .merge(analize_cost_int[['xyz_campaign_id','cost_of_interest']], on="xyz_campaign_id", how="left")
       .merge(analize_cpa[['xyz_campaign_id','CPA']], on="xyz_campaign_id", how="left")
)

#print(result)

#conv.to_csv('ads_tableu.csv', index=False)
#result.to_csv('convers_res.csv', index=False)

print('ok')

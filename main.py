
from data_cleaning import clean_data
from report_generator import generate_report

df=clean_data('../data/raw_sales_data.csv')
df.to_csv('../data/cleaned_data.csv',index=False)
generate_report(df,'../reports/summary_report.xlsx')
print('Pipeline completed')


import pandas as pd

def generate_report(df,outfile):
    summary=df.describe(include='all')
    summary.to_excel(outfile)

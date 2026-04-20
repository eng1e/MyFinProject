import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '14062001', 
    'database': 'FinRisk_Analytics'
}

try:
    print("Connecting to the database...")
    conn = mysql.connector.connect(**db_config)
    
    query = """
    SELECT 
        u.full_name, 
        cb.credit_score, 
        la.requested_amount,
        ((la.requested_amount / la.loan_term_months) / u.monthly_income) * 100 AS dti
    FROM Users u
    JOIN Credit_Bureau cb ON u.user_id = cb.user_id
    JOIN Loan_Applications la ON u.user_id = la.user_id;
    """
    
   
    df = pd.read_sql(query, conn)
    
    print("\n✅ Data extracted successfully:")
    print(df)

    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='full_name', y='dti', data=df, palette='viridis')
    plt.axhline(45, color='red', linestyle='--', label='Risk Threshold (45%)')
    plt.title('Credit Risk Analysis - DTI Ratio per Customer')
    plt.ylabel('Debt-to-Income Ratio (%)')
    plt.legend()
    
    print("\n chart created successfully ...")

    plt.savefig('credit_risk_analysis.png')

    plt.show()
    plt.show()

except Exception as e:
    print(f"an ERROR occurred: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
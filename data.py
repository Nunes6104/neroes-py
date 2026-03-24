from pathlib import Path
import pandas as pd

# Define the paths to the data files
data_path = Path(__file__).resolve().parent / "online+retail" / "Online+Retail.xlsx"
rfm_path = Path(__file__).resolve().parent / "online+retail" / "rfm.xlsx"
champions_path = Path(__file__).resolve().parent / "champions.xlsx"
at_risk_path = Path(__file__).resolve().parent / "at_risk_high_spenders.xlsx"

def cleanData(df: pd.DataFrame) -> pd.DataFrame:
	# Keep only records with a valid customer identifier.
	customer_id = df["CustomerID"]
	df = df[customer_id.notna() & customer_id.astype(str).str.strip().ne("")]
	# Remove cancelled orders represented by negative quantities.
	df = df[df["Quantity"] >= 0]
	return df

def rfmCalculation(df: pd.DataFrame) -> pd.DataFrame:
	# Calculate Recency, Frequency, and Monetary values for each customer.
	current_date = df["InvoiceDate"].max()
	rfm = df.groupby("CustomerID").agg(
		Recency=("InvoiceDate", lambda x: (current_date - x.max()).days),
		Frequency=("InvoiceNo", "nunique"),
		Monetary=("TotalPrice", "sum")
	)
	rfm.to_excel(rfm_path)
	if rfm_path.exists():
		print(f"\nRFM data saved to {rfm_path}")
	return rfm


def exportCustomerGroups(rfm: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
	#highest Monetary, Frequency, then lowest Recency.
	champions = (
		rfm.sort_values(["Monetary", "Frequency", "Recency"], ascending=[False, False, True])
		.head(50)
		.reset_index()
	)

	# At-risk high spenders come from the top 10% in Monetary 
	# and are ranked by inactivity first.
	high_spender_threshold = rfm["Monetary"].quantile(0.90)
	at_risk = (
		rfm[rfm["Monetary"] >= high_spender_threshold]
		.sort_values(["Recency", "Monetary", "Frequency"], ascending=[False, False, False])
		.head(50)
		.reset_index()
	)

	champions.to_excel(champions_path, index=False)
	if champions_path.exists():
		print(f"\nChampions data saved to {champions_path}")
	at_risk.to_excel(at_risk_path, index=False)
	if at_risk_path.exists():
		print(f"\nAt-risk high spenders data saved to {at_risk_path}")
	return champions, at_risk


if __name__ == "__main__":
	#read excel file
	df = pd.read_excel(data_path)
	#Execute the cleaning data from excel
	df = cleanData(df)
	#setup the totalprice for monetary calculation
	#and execute the rfm calculation and export it for a excel
	df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
	rfm = rfmCalculation(df)
	#calculate the top 50 buyers and the high spenders who stoped buying
	#then export them to excel files
	champions, at_risk = exportCustomerGroups(rfm)
	#show dataframes in console
	print(f"\n\nRFM Data:\n{rfm}")
	print(f"\n\nChampions:\n{champions}")
	print(f"\n\nAt-Risk High Spenders:\n{at_risk}")

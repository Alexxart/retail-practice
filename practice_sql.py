from pathlib import Path
import sqlite3, pandas as pd
R = Path.cwd()
con = sqlite3.connect("practice.db")
con.execute("PRAGMA foreign_keys=ON")
con.executescript((R/"sql/schema.sql").read_text())
for t in ["categories","products","customers","stores","warehouses","calendar","marketing_channels","promotions","orders","order_items","returns","deliveries","inventory"]:
    path = R/"data"/("processed" if t=="order_items" else "raw")/(t+".csv")
    pd.read_csv(path).to_sql(t,con,if_exists="append",index=False)
con.executescript((R/"sql/view.sql").read_text())
print(pd.read_sql_query("SELECT year,SUM(net) FROM sales GROUP BY year",con))
con.close()
from flask import Flask, jsonify
import pandas as pd
from sqlalchemy import create_engine

app = Flask(__name__)

# Kết nối PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:postgres@postgres:5432/sparkcontextdb")

@app.route("/customers", methods=["GET"])
def get_customers():
    # Đọc dữ liệu từ bảng 'customers'
    df = pd.read_sql("SELECT * FROM customers", engine)
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

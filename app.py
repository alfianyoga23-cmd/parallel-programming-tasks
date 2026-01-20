from flask import Flask, jsonify
import dask.dataframe as dd

app = Flask(__name__)

@app.route("/list")
def list_data():
    # path harus sesuai lokasi DB di container
    df = dd.read_sql_table("items", "sqlite:///data/data.db", index_col="id")
    return jsonify(df.compute().to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8123)

from flask import Flask, jsonify
import gspread
from google.oauth2.service_account import Credentials

app = Flask(__name__)

# koneksi google sheet
creds = Credentials.from_service_account_file("service_account.json", scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"])
client = gspread.authorize(creds)
sheet = client.open("DataSiswa").worksheet("Sheet1")

@app.route("/get_siswa")
def get_siswa():
    data = sheet.get_all_records()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)

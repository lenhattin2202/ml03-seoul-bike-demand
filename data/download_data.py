import os
import urllib.request
import pandas as pd

DATA_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00560/SeoulBikeData.csv"
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "SeoulBikeData.csv")

def main():
    if not os.path.exists(OUTPUT_PATH):
        print("Đang tải dữ liệu Seoul Bike Sharing Demand từ UCI...")
        urllib.request.urlretrieve(DATA_URL, OUTPUT_PATH)
        print("Tải hoàn tất!")

    df = pd.read_csv(OUTPUT_PATH, encoding="latin1")
    print(f"Số dòng: {df.shape[0]} | Số cột: {df.shape[1]}")
    print("Số giờ không hoạt động (Functioning Day == No):", (df["Functioning Day"] == "No").sum())

if __name__ == "__main__":
    main()

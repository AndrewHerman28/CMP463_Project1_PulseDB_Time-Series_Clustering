from mat73 import loadmat
import glob
import csv

pulseDB_path = "/Users/andrewherman/Downloads/PulseDB" #Path to mat files
output_path = "/Users/andrewherman/CMP463/Project 1/ABP_DB.csv" #Path to output csv file
mat_files = glob.glob(f"{pulseDB_path}/*.mat")

with open(output_path, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)

    for i, file in enumerate(mat_files):
        print(f"Processing {file}", round(i / 100, 2) * 100)
        try:
            #If mat found, read first 20 rows of subjects artery blood pressure data
            mat_file = loadmat(file)
            for j, seg in enumerate(mat_file["Subj_Wins"]["ABP_Raw"][:20]):
                row = [i, j] + [float(val) for val in seg[0]]
                writer.writerow(row)
        except Exception as e:
            #File not found
            print(f"Skipped {file}: {e}")
            continue

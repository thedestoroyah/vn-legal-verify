"""
Chuong trinh trich xuat cac cot du lieu tu file CSV
=====================================================
Trich xuat hai cot 'id' va 'answer' tu results.csv sang file CSV moi.
"""

import csv
import os


class CsvColumnExtractor:
    """
    Lop chiu trach nhiem doc file CSV nguon va trich xuat cac cot duoc chi dinh ra file CSV moi.
    """

    def __init__(self, input_file_path, output_file_path, target_columns):
        """
        Khoi tao bo trich xuat cot du lieu CSV.

        Input:
            input_file_path (str): Duong dan den file CSV nguon.
            output_file_path (str): Duong dan den file CSV dau ra.
            target_columns (list): Danh sach ten cac cot can trich xuat.

        Output:
            None.
        """
        self.input_file_path = input_file_path
        self.output_file_path = output_file_path
        self.target_columns = target_columns

    def extract(self):
        """
        Thuc hien doc file CSV nguon va ghi cac cot can lay vao file CSV dich.

        Input:
            Khong co.

        Output:
            int: So luong dong du lieu da duoc trich xuat thanh cong.
        """
        if not os.path.exists(self.input_file_path):
            raise FileNotFoundError(f"Source file not found: {self.input_file_path}")

        extracted_count = 0
        with open(self.input_file_path, "r", encoding="utf-8") as infile:
            reader = csv.DictReader(infile)

            # Kiem tra xem tat ca cac cot can lay co trong file CSV nguon hay khong
            for col in self.target_columns:
                if col not in reader.fieldnames:
                    raise KeyError(f"Column '{col}' not found in source file headers.")

            with open(self.output_file_path, "w", newline="", encoding="utf-8") as outfile:
                writer = csv.DictWriter(outfile, fieldnames=self.target_columns)
                writer.writeheader()

                for row in reader:
                    extracted_row = {col: row[col] for col in self.target_columns}
                    writer.writerow(extracted_row)
                    extracted_count += 1

        return extracted_count


def main():
    """
    Ham thuc thi chinh cua chuong trinh trich xuat cot.

    Input:
        Khong co.

    Output:
        None.
    """
    input_file = "results.csv"
    output_file = "results_id_answer.csv"
    target_columns = ["id", "answer"]

    extractor = CsvColumnExtractor(
        input_file_path=input_file,
        output_file_path=output_file,
        target_columns=target_columns,
    )

    total_rows = extractor.extract()
    print(f"Extraction completed successfully.")
    print(f"Extracted {total_rows} rows from '{input_file}' to '{output_file}'.")


if __name__ == "__main__":
    main()

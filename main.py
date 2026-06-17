import argparse

from cleaner import run


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean Excel/CSV data and extract PDF text keywords.")
    parser.add_argument("--input-table", default="data/sample_orders.csv")
    parser.add_argument("--input-pdf", default="data/sample_contract.txt")
    parser.add_argument("--output-excel", default="outputs/cleaned_data.xlsx")
    parser.add_argument("--output-report", default="outputs/summary_report.md")
    args = parser.parse_args()
    run(args.input_table, args.input_pdf, args.output_excel, args.output_report)
    print(f"Generated {args.output_excel} and {args.output_report}")


if __name__ == "__main__":
    main()

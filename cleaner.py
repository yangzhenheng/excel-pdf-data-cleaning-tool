from pathlib import Path
import re

import pandas as pd


STANDARD_COLUMNS = {
    "customer_name": "customer_name",
    "phone": "phone",
    "amount": "amount",
    "status": "status",
    "order_date": "order_date",
}


def read_excel_or_csv(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path)


def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns={col: STANDARD_COLUMNS.get(col.strip(), col.strip()) for col in df.columns})
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].astype(str).str.strip()
    df["status"] = df["status"].str.lower().replace({"paid": "paid", "pending": "pending"})
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce").dt.date
    df = df.drop_duplicates()
    return df


def extract_pdf_text(path: Path) -> str:
    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8")
    import pdfplumber

    text_parts = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)


def extract_keywords(text: str) -> list[str]:
    keywords = re.findall(r"\b[A-Za-z][A-Za-z0-9-]{3,}\b|[\u4e00-\u9fff]{2,}", text)
    seen = []
    for word in keywords:
        normalized = word.lower()
        if normalized not in seen:
            seen.append(normalized)
    return seen[:20]


def build_summary(df: pd.DataFrame, pdf_text: str) -> str:
    keywords = extract_keywords(pdf_text)
    lines = [
        "# 数据清洗摘要报告",
        "",
        f"- 清洗后记录数：{len(df)}",
        f"- 总金额：{df['amount'].sum():.2f}",
        f"- 已支付订单数：{int((df['status'] == 'paid').sum())}",
        f"- PDF/文本关键词：{', '.join(keywords) if keywords else '无'}",
        "",
        "## 字段标准化",
        "- customer_name：去除首尾空格",
        "- phone：保留原始号码字段",
        "- amount：转换为数值",
        "- status：统一为小写状态",
        "- order_date：统一为日期格式",
        "",
    ]
    return "\n".join(lines)


def run(input_table: str, input_pdf: str, output_excel: str, output_report: str) -> None:
    df = read_excel_or_csv(Path(input_table))
    cleaned = clean_orders(df)
    pdf_text = extract_pdf_text(Path(input_pdf))
    Path(output_excel).parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_excel(output_excel, index=False)
    Path(output_report).write_text(build_summary(cleaned, pdf_text), encoding="utf-8")

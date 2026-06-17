# excel-pdf-data-cleaning-tool

Excel/PDF 数据清洗与信息提取工具 Demo。工具使用 Python 读取 Excel 或 CSV，借助 pandas/openpyxl 清洗字段，并使用 pdfplumber 提取 PDF 文本关键词，最终输出清洗后的 Excel 文件和 Markdown 摘要报告。示例数据为 demo 订单与合同文本。

## 核心功能

- 读取 Excel 或 CSV 表格数据
- 使用 pandas/openpyxl 清洗字段
- 使用 pdfplumber 提取 PDF 文本
- 支持关键词提取
- 支持字段标准化、日期格式化、金额转换和去重
- 输出 `cleaned_data.xlsx` 和 `summary_report.md`

## 技术栈

Python、pandas、openpyxl、pdfplumber、Markdown、Git。

## 运行方式

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py --input-table data/sample_orders.csv --input-pdf data/sample_contract.txt
```

输出文件位于 `outputs/` 目录。

## 岗位匹配能力

该项目体现 Python 数据处理、Excel/PDF 信息提取、字段标准化、自动报告生成和后台批处理工具开发能力，适合 AI 助理工程师处理业务资料、搭建知识库前的数据准备场景。

## 目录结构

```text
cleaner.py              清洗和提取核心逻辑
main.py                 CLI 入口
data/                   demo 输入数据
outputs/                清洗结果和摘要报告
operation_guide.md      操作指南
requirements.txt        Python 依赖
```

## 演示说明

运行默认命令会读取 demo 订单数据和 demo 合同文本，生成 `outputs/cleaned_data.xlsx` 与 `outputs/summary_report.md`。

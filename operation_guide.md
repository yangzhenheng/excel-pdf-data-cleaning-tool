# 操作指南

## 适用场景

该工具用于处理订单、客户、合同等 Excel/PDF 资料，完成字段清洗、格式标准化、关键词提取和摘要报告生成。

## 操作步骤

1. 将 Excel 或 CSV 文件放入 `data/` 目录。
2. 将 PDF 文件放入 `data/` 目录，也可使用 demo 文本文件进行快速演示。
3. 安装依赖：`pip install -r requirements.txt`。
4. 运行命令：

```bash
python main.py --input-table data/sample_orders.csv --input-pdf data/sample_contract.txt
```

5. 查看 `outputs/cleaned_data.xlsx` 和 `outputs/summary_report.md`。

## 字段规则

- 文本字段去除首尾空格
- 金额字段转换为数值
- 日期字段统一转换为日期
- 状态字段统一为小写
- 重复记录自动去重

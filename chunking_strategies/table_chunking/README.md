# Table Chunking

Extract and chunk tables from PDFs.

## 📊 Sample Data

```
PDF Page with table:

"Our quarterly results are shown below:

| Quarter | Revenue | Profit | Growth |
|---------|---------|--------|--------|
| Q1 2024 | $1.2M   | $300K  | 15%    |
| Q2 2024 | $1.5M   | $400K  | 25%    |
| Q3 2024 | $1.8M   | $500K  | 20%    |

The growth trend indicates strong performance."
```

## 🔄 How It Chunks

### Markdown Format

```python
chunks = table_chunker("report.pdf", table_format="markdown")
```

**Output:**
```
Chunk 1:
{
  "type": "table",
  "page": 1,
  "table_index": 0,
  "num_rows": 4,
  "num_cols": 4,
  "table_data":
    "| Quarter | Revenue | Profit | Growth |
     |---------|---------|--------|--------|
     | Q1 2024 | $1.2M   | $300K  | 15%    |
     | Q2 2024 | $1.5M   | $400K  | 25%    |
     | Q3 2024 | $1.8M   | $500K  | 20%    |",
  "context_before": "Our quarterly results are shown below:",
  "context_after": "The growth trend indicates strong performance."
}
```

### CSV Format

```python
chunks = table_chunker("report.pdf", table_format="csv")
```

**Output:**
```
Chunk 1:
{
  "table_data":
    "Quarter,Revenue,Profit,Growth
     Q1 2024,$1.2M,$300K,15%
     Q2 2024,$1.5M,$400K,25%
     Q3 2024,$1.8M,$500K,20%"
}
```

### Dictionary Format

```python
chunks = table_chunker("report.pdf", table_format="dict")
```

**Output:**
```
Chunk 1:
{
  "table_data": [
    {"Quarter": "Q1 2024", "Revenue": "$1.2M", "Profit": "$300K", "Growth": "15%"},
    {"Quarter": "Q2 2024", "Revenue": "$1.5M", "Profit": "$400K", "Growth": "25%"},
    {"Quarter": "Q3 2024", "Revenue": "$1.8M", "Profit": "$500K", "Growth": "20%"}
  ]
}
```

## 💡 Quick Usage

```python
# Extract all tables
tables = table_chunker("financial_report.pdf", table_format="markdown")

for table in tables:
    print(f"Table on page {table['page']}")
    print(f"Size: {table['num_rows']} rows × {table['num_cols']} columns")
    print(table['table_data'])
    print()

# Process as data
tables_dict = table_chunker("report.pdf", table_format="dict")
for table in tables_dict:
    for row in table['table_data']:
        revenue = row['Revenue']
        print(f"Revenue: {revenue}")
```

## 🎯 Real Example Output

```
Input PDF: Sales report with 3 tables across 5 pages

Output:
Found 3 tables

Table 1 (Page 2): 10 rows × 4 columns
Table 2 (Page 3): 5 rows × 6 columns
Table 3 (Page 4): 8 rows × 3 columns

Total data extracted: 23 rows
```

## ✅ Best For
- Financial reports
- Data extraction
- Spreadsheet-like PDFs
- Statistical tables

## ❌ Not Ideal For
- PDFs without tables
- Complex nested tables
- Image-based tables (needs OCR)

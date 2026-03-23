# Docling Chunking

Advanced document parsing with better table/layout understanding than basic PyPDF.

## 📊 Sample Data

```
Complex PDF with mixed content:

Page 1:
"# Financial Report Q3 2024

## Executive Summary
Revenue increased by 25% this quarter.

[TABLE: Quarterly Performance]
| Metric    | Q2    | Q3    | Change |
|-----------|-------|-------|--------|
| Revenue   | $1.2M | $1.5M | +25%   |
| Customers | 450   | 580   | +29%   |

[FIGURE: Growth chart showing upward trend]

The results exceed our projections."
```

## 🔄 How It Chunks

```python
chunks = docling_chunker("report.pdf", chunk_size=500, extract_tables=True)
```

**Output:**
```
Chunk 1:
{
  "text": "# Financial Report Q3 2024\n\n## Executive Summary\nRevenue increased by 25%...",
  "elements": [
    {"type": "heading", "text": "Financial Report Q3 2024"},
    {"type": "heading", "text": "Executive Summary"},
    {"type": "paragraph", "text": "Revenue increased by 25% this quarter."}
  ],
  "tables": [],
  "chunk_index": 0,
  "total_chunks": 3
}

Chunk 2:
{
  "text": "[TABLE: Quarterly Performance]\n...",
  "elements": [
    {"type": "paragraph", "text": "Quarterly Performance"}
  ],
  "tables": [
    {
      "type": "table",
      "caption": "Quarterly Performance",
      "rows": [
        {"Metric": "Revenue", "Q2": "$1.2M", "Q3": "$1.5M", "Change": "+25%"},
        {"Metric": "Customers", "Q2": "450", "Q3": "580", "Change": "+29%"}
      ],
      "text": "| Metric | Q2 | Q3 | Change |\n..."
    }
  ],
  "chunk_index": 1,
  "total_chunks": 3
}

Chunk 3:
{
  "text": "The results exceed our projections.",
  "elements": [
    {"type": "paragraph", "text": "The results exceed our projections."}
  ],
  "tables": [],
  "chunk_index": 2,
  "total_chunks": 3
}
```

## 🆚 Comparison: Docling vs PyPDF

**Same table extracted:**

### With PyPDF:
```
"Metric Q2 Q3 Change Revenue $1.2M $1.5M +25% Customers 450 580 +29%"
```
❌ Table structure lost, hard to parse

### With Docling:
```
{
  "rows": [
    {"Metric": "Revenue", "Q2": "$1.2M", "Q3": "$1.5M", "Change": "+25%"},
    {"Metric": "Customers", "Q2": "450", "Q3": "580", "Change": "+29%"}
  ]
}
```
✅ Table structure preserved, easy to query

## 💡 Quick Usage

```python
# Extract with table preservation
chunks = docling_chunker("complex_report.pdf", chunk_size=1500, extract_tables=True)

# Access structured data
for chunk in chunks:
    print(f"Chunk {chunk['chunk_index']} of {chunk['total_chunks']}")

    # Check for tables
    if chunk['tables']:
        print(f"  📊 Contains {len(chunk['tables'])} table(s)")
        for table in chunk['tables']:
            print(f"     Table: {table['caption']}")
            print(f"     Rows: {len(table['rows'])}")

    # Check elements
    headings = [e for e in chunk['elements'] if e['type'] == 'heading']
    print(f"  📝 {len(headings)} headings")
```

## 🎯 Real Example

```
Input: Complex research paper (30 pages, 8 tables, 15 figures)

PyPDF output:
- Tables appear as garbled text
- Figure captions mixed with body text
- Layout confusion in multi-column sections

Docling output:
- 8 tables extracted with structure
- Figure captions properly identified
- Multi-column layout correctly parsed
- Document hierarchy preserved
```

## ✅ Best For
- Complex PDFs with tables
- Financial reports
- Research papers
- Multi-column layouts
- Documents with figures/charts

## ❌ Not Ideal For
- Simple text documents (overkill)
- First run (slower initialization)
- Real-time processing

## ⚠️ Note
First run downloads Docling models. More accurate than PyPDF but slightly slower.

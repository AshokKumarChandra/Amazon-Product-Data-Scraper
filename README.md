# 📦 Amazon Product Data Scraper

A fully automated Amazon product crawler built with **Python**, **Scrapy**, and **Pandas**.  
This tool reads Amazon ASINs from an Excel file (`product_ids.xlsx`), scrapes detailed product information from Amazon, and exports clean structured datasets in both **CSV** and **Excel** formats.

---

## 🚀 Features

- 📥 Reads product IDs from **product_ids.xlsx**
- 🔗 Automatically constructs Amazon product URLs
- 🕷️ Scrapes key product details:
  - Product Title  
  - Price  
  - Brand & Manufacturer  
  - Product Dimensions & Weight  
  - Description  
  - “About This Item” section  
  - Technical Specifications  
  - Product Information Table  
  - Image URL  
- 🧹 Removes duplicate records
- 📤 Outputs:
  - **Amazon_results.csv**
  - **Amazon_results.xlsx**
- 🔄 Uses rotating User-Agent list for safer scraping
- 🐍 Runs Scrapy programmatically — no command-line spider execution needed

---

## 📂 Project Structure

```bash
.
├── amazon_web_crawler.py
├── product_ids.xlsx   # Input file
├── Amazon_results.csv # Generated output
└── Amazon_results.xlsx
```

---

## 📄 Input File Format

The script expects:

**File:** `product_ids.xlsx`  
**Column A:** List of ASINs  

Example:

| Product ID |
|------------|
| B09G3HRMVB |
| B0C5XYZ123 |
| B07ABC7890 |

---

## 📤 Output Files

### ✔ Amazon_results.csv  
Generated automatically after scraping.

### ✔ Amazon_results.xlsx  
Generated after duplicate cleanup.

Both contain:

- Product ID  
- Product Title  
- Price  
- Brand  
- Manufacturer  
- Product Dimensions  
- Item Weight  
- Description  
- About This Item  
- Specifications  
- Product Information  
- Image URL  
- Source URL  

---

## ⚙️ Installation & Setup

### 1️⃣ Create virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Linux / macOS
venv\Scripts\activate    # On Windows
```

### 2️⃣ Install Dependencies

```bash
pip install scrapy pandas openpyxl
```

### 3️⃣ Run the Script

```bash
python amazon_web_crawler.py
```

The crawler will start fetching data and generate the output files automatically.

---

## 🧠 How It Works

1. Loads ASINs from the Excel input file  
2. Builds URLs: `https://www.amazon.com/dp/<ASIN>`  
3. Scrapes the Amazon product page using CSS selectors  
4. Extracts all structured information  
5. Stores results in a CSV file  
6. Removes duplicate product entries  
7. Saves final cleaned data to both CSV and XLSX formats  

---

## 🛑 Important Notes

- Amazon frequently changes its HTML layout; selectors may require updates.
- Excessive scraping may trigger Amazon’s anti-bot systems.
- Intended strictly for **educational, research, and personal use**.
- Always respect Amazon’s Terms of Service.

---

## 🛠 Tech Stack

- **Python 3.x**
- **Scrapy**
- **Pandas**
- **Regex**
- **CrawlerProcess API**

---

## 🤝 Contributions

Feel free to open issues, suggest improvements, or submit pull requests!

---

## ⭐ Support

If you find this project helpful, consider giving the repository a **star** ⭐ on GitHub!

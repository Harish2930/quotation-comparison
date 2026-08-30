# Quotation Comparison Agent

> A Python-based, AI-powered tool designed to automate and streamline the process of comparing quotations from Excel files.

## 🚀 Features
*   **AI-Powered Analysis:** Leverages the Google Gemini API to intelligently parse, extract, and compare quotation data.
*   **Excel Integration:** Seamlessly reads and processes quotation data directly from `.xlsx` spreadsheets.
*   **Secure Configuration:** Uses environment variables to securely manage API keys and local configuration.
*   **Automated Comparison:** Quickly highlights differences, best pricing, or matching criteria across multiple quotation documents.

## 💻 Tech Stack
*   **Language:** Python (3.x+)
*   **Core Libraries:** 
    *   `google-genai` - For interacting with Google's Gemini models.
    *   `openpyxl` - For reading and writing Excel 2010 xlsx/xlsm/xltx/xltm files.
    *   `python-dotenv` - For loading environment variables from a `.env` file.

## 🛠️ Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Harish2930/quotation-comparison.git](https://github.com/Harish2930/quotation-comparison.git)
    cd quotation-comparison
    ```

2.  **Create and activate a virtual environment:**
    *   **Windows (PowerShell):**
        ```powershell
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        ```
    *   **Mac/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install dependencies:**
    Install the required libraries manually or via `requirements.txt`:
    ```bash
    pip install openpyxl python-dotenv google-genai
    ```
    *(If using a requirements file: `pip install -r requirements.txt`)*

4.  **Configure Environment Variables:**
    Create a `.env` file in the root directory of the project and add your Gemini API key:
    ```env
    GEMINI_API_KEY=your_google_gemini_api_key_here
    ```

5.  **Run the application:**
    ```bash
    python app.py
    ```

## 📂 Project Structure
```text
quotation-comparison/
│
├── app.py               # Main application script and entry point
├── .env.example         # Example template for environment variables
├── requirements.txt     # Python dependencies 
└── README.md            # Project documentation

# Rental Analytics (Streamlit)

A starter analytics app using **Python + Streamlit**.

## Quick Start

1. Create a virtual environment
   - Windows PowerShell:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
2. Install dependencies
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the app
   ```powershell
   streamlit run app.py
   ```

## Project Structure

- `app.py` - Streamlit app entrypoint (renders app shell)
- `tabs/t1_rental_projection_comparison.py` - Rental Projection Comparison tab UI
- `services/rental_comparison_service.py` - Rental comparison calculations and constants
- `requirements.txt` - Python dependencies

## Next Iterations

- Add date range filters and neighborhood drilldowns
- Add forecasting (e.g., monthly revenue trend)
- Add export buttons for filtered data/reports

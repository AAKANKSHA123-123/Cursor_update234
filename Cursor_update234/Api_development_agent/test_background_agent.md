# Testing Background Agent Demo

## Quick Test Guide

### Step 1: Install Required Package
```powershell
pip install watchdog
```

### Step 2: Run the Background Agent Demo
```powershell
python demo_background_agent.py
```

### Step 3: Select a Project
- The script will show available API projects
- Select one (or press Enter for first one)
- Agent starts watching

### Step 4: Make a Change
1. Open any `.py` file in the watched project
2. Make a small change (add a comment, etc.)
3. Save the file (Ctrl+S)
4. Watch the terminal - pytest runs automatically!

### Step 5: See Results
- Terminal shows: "🔍 Background Agent: Detected change..."
- Tests run automatically
- Results displayed

## Example Test

1. **Start the agent:**
   ```powershell
   python demo_background_agent.py
   ```

2. **Select project:** `product_catalog_api` (press Enter)

3. **Make a change:**
   - Open: `product_catalog_api/app/models/product.py`
   - Add: `# Test change at line 7`
   - Save (Ctrl+S)

4. **Watch terminal:**
   - See: "Detected change in product.py"
   - See: "Running pytest automatically..."
   - See: Test results

## What You'll See

```
============================================================
🔍 Background Agent: Detected change in product.py
📁 File: product_catalog_api\app\models\product.py
============================================================
🚀 Running pytest automatically...

tests/test_products.py::test_create_product PASSED
tests/test_products.py::test_list_products PASSED
...
✅ Tests passed!

============================================================
👀 Background Agent continues watching...
============================================================
```

## Stop the Agent

Press `Ctrl+C` to stop watching.

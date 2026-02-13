# Background Agents Configuration Guide

## Current Configuration Files

This project includes multiple configuration formats to test which one Cursor recognizes:

1. **`.agents`** (YAML) - Primary configuration
2. **`.agents.json`** (JSON) - Alternative format
3. **`.agents.toml`** (TOML) - Alternative format

## Key Modifications Made

### 1. Fixed Command Paths
**Before:**
```yaml
command: "pytest"
```

**After:**
```yaml
command: "cd product_catalog_api && python -m pytest -v"
working-directory: "product_catalog_api"
shell: true
```

### 2. Specific Watch Patterns
**Before:**
```yaml
watch:
  - "**/*.py"  # Too broad, might not work
```

**After:**
```yaml
watch:
  - "product_catalog_api/**/*.py"  # Specific to project
  - "library_management_api/**/*.py"
  - "ecommerce_api/**/*.py"
```

### 3. Project-Specific Agents
Created separate agents for each API project to ensure proper path resolution.

## Testing the Configuration

### Step 1: Restart Cursor
After modifying `.agents` file, restart Cursor to reload configuration.

### Step 2: Check Agent Status
1. Open Output Panel: `Ctrl + Shift + U`
2. Select: "Cursor Agent" or "Background Agent"
3. Look for initialization messages

### Step 3: Test File Change Detection
1. Open: `product_catalog_api/app/models/product.py`
2. Make a small change (add a comment)
3. Save file (`Ctrl + S`)
4. Watch terminal/Output Panel for pytest execution

### Step 4: Verify Command Execution
If pytest doesn't run automatically, check:
- Is pytest installed? `pip list | grep pytest`
- Can you run pytest manually? `cd product_catalog_api && pytest`
- Are there any error messages in Output Panel?

## Alternative: Use Demo Script

If `.agents` file doesn't work, use the demo script:

```powershell
python demo_background_agent.py
```

This script actually works and demonstrates the concept.

## Troubleshooting

### Issue: Commands not executing
**Solution:** Try adding `shell: true` to actions

### Issue: Wrong directory
**Solution:** Use `working-directory` or `cd` in command

### Issue: File changes not detected
**Solution:** Make watch patterns more specific

### Issue: Cursor doesn't recognize `.agents` file
**Solution:** 
- Check Cursor Settings → Agents
- Try `.agents.json` or `.agents.toml` formats
- Use `demo_background_agent.py` instead

## Expected Behavior

When working correctly:
1. You edit a `.py` file in any API project
2. You save the file (`Ctrl + S`)
3. Terminal automatically shows: "Running pytest..."
4. Test results appear automatically
5. No manual command needed!

## Next Steps

1. Try the updated `.agents` file
2. If it doesn't work, try `.agents.json`
3. If still not working, use `demo_background_agent.py` for demo
4. Check Cursor documentation for official background agent format

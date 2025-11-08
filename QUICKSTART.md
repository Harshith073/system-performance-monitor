# Quick Start Guide

Get the System Performance Monitor up and running in 3 simple steps!

## Linux / macOS

```bash
# 1. Make the run script executable (first time only)
chmod +x run.sh

# 2. Run the application
./run.sh
```

The script will automatically:
- Create a virtual environment if needed
- Install all dependencies
- Start the web server

## Windows

```batch
# Simply double-click run.bat or run from command prompt:
run.bat
```

## Manual Installation

If you prefer manual setup:

```bash
# 1. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python app.py
```

## Access the Dashboard

Once the server is running, open your web browser and navigate to:

```
http://localhost:5000
```

You should see the System Performance Monitor dashboard with real-time metrics!

## Testing

To verify everything is working correctly:

```bash
python test_monitor.py
```

This will run tests on the monitoring and logging components.

## Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

## Configuration

Edit `config.json` to customize:
- Refresh interval (default: 2 seconds)
- Logging settings
- Server port (default: 5000)

Or use the Settings section in the web interface.

## Troubleshooting

**Port already in use?**
- Change the port in `config.json`
- Or stop the process using port 5000

**Dependencies not installing?**
- Ensure you have Python 3.7+ installed
- Try: `pip install --upgrade pip` first

**Dashboard not loading?**
- Check the terminal for error messages
- Verify your firewall isn't blocking port 5000
- Try accessing via `http://127.0.0.1:5000`

## Next Steps

- Explore the different metric cards
- Try exporting data to CSV or JSON
- View statistics to see trends over time
- Adjust the refresh interval for your needs

For detailed information, see the full [README.md](README.md).

Happy monitoring!

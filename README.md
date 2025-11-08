# System Performance Monitor

A real-time monitoring tool that displays system metrics like CPU load, RAM usage, disk I/O, and active processes through a clean, modern web dashboard.

![Dashboard Preview](https://img.shields.io/badge/Python-3.7+-blue.svg) ![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

- **Real-time Monitoring**: Live updates of system metrics with configurable refresh intervals
- **Comprehensive Metrics**:
  - CPU usage (overall and per-core)
  - RAM usage and swap memory
  - Disk I/O (read/write rates and partition usage)
  - Network I/O (sent/received data)
  - Active processes (sorted by CPU and memory usage)
- **Dynamic Charts**: Beautiful, interactive charts powered by Chart.js
- **Data Logging**: Automatic logging of system metrics to files
- **Data Export**: Export performance data to CSV or JSON formats
- **Statistics**: View aggregated statistics (min, max, average) over time
- **Configurable**: Adjust refresh intervals and logging settings
- **Responsive Design**: Clean, modern UI that works on desktop and mobile

## Technology Stack

- **Backend**: Python 3.7+, Flask, Flask-SocketIO
- **System Monitoring**: psutil library
- **Real-time Communication**: Socket.IO with WebSocket support
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Charts**: Chart.js
- **Server**: Eventlet (async support)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd system-performance-monitor
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the dashboard**:
   Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
system-performance-monitor/
├── app.py                  # Main Flask application with WebSocket support
├── monitor.py             # System monitoring module using psutil
├── logger.py              # Logging and data export functionality
├── config.json            # Configuration file
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main dashboard HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Dashboard styling
│   └── js/
│       └── main.js       # Frontend JavaScript and charts
├── logs/                  # System metrics logs (auto-created)
└── exports/              # Exported data files (auto-created)
```

## Configuration

Edit `config.json` to customize the monitoring settings:

```json
{
  "refresh_interval": 2,        // Update interval in seconds
  "enable_logging": true,        // Enable/disable metric logging
  "log_file": "logs/system_metrics.log",
  "max_log_entries": 1000,      // Maximum entries to keep in memory
  "port": 5000,                 // Web server port
  "host": "0.0.0.0"            // Web server host
}
```

You can also adjust settings through the web interface without restarting the application.

## Usage

### Dashboard Sections

1. **System Information**: Displays uptime, boot time, CPU cores, and process count

2. **Main Metrics Cards**:
   - **CPU Usage**: Real-time CPU utilization with frequency and core information
   - **Memory Usage**: RAM usage with detailed breakdown
   - **Disk I/O**: Read/write rates and partition usage
   - **Network I/O**: Data sent/received over the network

3. **CPU Per-Core Chart**: Visual representation of individual CPU core usage

4. **Process Lists**: Top 10 processes by CPU and memory usage

5. **Controls**:
   - Adjust refresh interval
   - Enable/disable logging
   - Export data to CSV or JSON
   - View statistics
   - Clear logs

### Exporting Data

Click "Export to CSV" or "Export to JSON" to download performance data for analysis in external tools like Excel, Python, or R.

### Viewing Statistics

Click "View Statistics" to see aggregated metrics including:
- Average, minimum, and maximum CPU usage
- Average, minimum, and maximum memory usage
- Time range of collected data
- Total number of logged entries

## Use Cases

- **System Administration**: Monitor server performance and resource usage
- **Development**: Identify performance bottlenecks in applications
- **Testing**: Track system behavior under different loads
- **Learning**: Understand system-level programming and process management
- **Troubleshooting**: Detect resource-heavy programs and performance issues

## API Endpoints

The application provides REST API endpoints for programmatic access:

- `GET /api/metrics` - Get current system metrics
- `GET /api/config` - Get current configuration
- `POST /api/config` - Update configuration
- `GET /api/history?count=50` - Get historical metrics
- `GET /api/statistics` - Get aggregated statistics
- `GET /api/export/csv` - Export data as CSV
- `GET /api/export/json` - Export data as JSON
- `POST /api/clear_logs` - Clear logged metrics

## Testing the Monitor

To test the core monitoring functionality without the web interface:

```bash
python monitor.py
```

This will output current system metrics in JSON format.

## Performance Considerations

- The default refresh interval is 2 seconds, which provides a good balance between responsiveness and system load
- Logging is enabled by default but can be disabled for reduced disk I/O
- The in-memory buffer keeps the last 1000 metric entries to prevent memory overflow
- Charts display the last 30 data points for optimal performance

## Browser Compatibility

- Chrome/Edge (recommended)
- Firefox
- Safari
- Opera

Modern browsers with WebSocket support are required.

## Troubleshooting

**Issue**: Dashboard not updating
- Check if the WebSocket connection shows "Connected" in the header
- Verify the Flask server is running without errors
- Check browser console for JavaScript errors

**Issue**: Permission errors when accessing system metrics
- Some metrics may require elevated privileges on certain systems
- Run with appropriate permissions or adjust system policies

**Issue**: High CPU usage
- Increase the refresh interval in settings
- Disable logging if not needed
- Reduce the number of data points displayed in charts

## Learning Outcomes

This project helps you learn:
- System-level programming with Python
- Process management and resource monitoring
- Real-time web applications with WebSockets
- Data visualization with JavaScript
- Flask web framework and REST APIs
- Asynchronous programming in Python

## Future Enhancements

Potential features to add:
- Historical data analysis with trend prediction
- Email/SMS alerts for threshold violations
- Multi-system monitoring (monitor remote servers)
- Docker container monitoring
- GPU monitoring support
- Custom dashboard layouts
- Dark mode theme

## License

MIT License - feel free to use this project for learning and development.

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## Author

Created as an educational project to demonstrate system monitoring, real-time data visualization, and modern web development with Python.

---

**Note**: This tool is designed for educational purposes and local system monitoring. For production environments, consider enterprise-grade monitoring solutions like Prometheus, Grafana, or Datadog.

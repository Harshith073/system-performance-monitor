"""
System Performance Monitor - Logging and Export module
Handles statistics logging and data export functionality
"""

import json
import csv
import os
from datetime import datetime
from typing import List, Dict, Any
from collections import deque


class MetricsLogger:
    """Handles logging of system metrics and export functionality"""

    def __init__(self, log_file: str = 'logs/system_metrics.log', max_entries: int = 1000):
        self.log_file = log_file
        self.max_entries = max_entries
        self.metrics_buffer = deque(maxlen=max_entries)
        self._ensure_log_directory()

    def _ensure_log_directory(self):
        """Create log directory if it doesn't exist"""
        log_dir = os.path.dirname(self.log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)

    def log_metrics(self, metrics: Dict[str, Any]):
        """Add metrics to the buffer and optionally write to file"""
        # Create a simplified version for logging
        log_entry = {
            'timestamp': metrics['timestamp'],
            'cpu_percent': metrics['cpu']['overall'],
            'memory_percent': metrics['memory']['percent'],
            'memory_used_gb': round(metrics['memory']['used'] / (1024**3), 2),
            'disk_read_mb': round(metrics['disk']['io']['read_bytes'] / (1024**2), 2),
            'disk_write_mb': round(metrics['disk']['io']['write_bytes'] / (1024**2), 2),
            'network_sent_mb': round(metrics['network']['bytes_sent'] / (1024**2), 2),
            'network_recv_mb': round(metrics['network']['bytes_recv'] / (1024**2), 2),
        }

        self.metrics_buffer.append(log_entry)

        # Append to log file
        try:
            with open(self.log_file, 'a') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            print(f"Error writing to log file: {e}")

    def get_recent_metrics(self, count: int = 50) -> List[Dict[str, Any]]:
        """Get the most recent metrics from buffer"""
        return list(self.metrics_buffer)[-count:]

    def export_to_csv(self, output_file: str, count: int = None) -> str:
        """Export metrics to CSV file"""
        metrics_to_export = list(self.metrics_buffer) if count is None else list(self.metrics_buffer)[-count:]

        if not metrics_to_export:
            return "No data to export"

        # Ensure export directory exists
        export_dir = os.path.dirname(output_file)
        if export_dir and not os.path.exists(export_dir):
            os.makedirs(export_dir)

        try:
            with open(output_file, 'w', newline='') as csvfile:
                fieldnames = metrics_to_export[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()
                for entry in metrics_to_export:
                    writer.writerow(entry)

            return f"Successfully exported {len(metrics_to_export)} entries to {output_file}"
        except Exception as e:
            return f"Error exporting to CSV: {e}"

    def export_to_json(self, output_file: str, count: int = None) -> str:
        """Export metrics to JSON file"""
        metrics_to_export = list(self.metrics_buffer) if count is None else list(self.metrics_buffer)[-count:]

        if not metrics_to_export:
            return "No data to export"

        # Ensure export directory exists
        export_dir = os.path.dirname(output_file)
        if export_dir and not os.path.exists(export_dir):
            os.makedirs(export_dir)

        try:
            with open(output_file, 'w') as jsonfile:
                json.dump(metrics_to_export, jsonfile, indent=2)

            return f"Successfully exported {len(metrics_to_export)} entries to {output_file}"
        except Exception as e:
            return f"Error exporting to JSON: {e}"

    def get_statistics(self) -> Dict[str, Any]:
        """Calculate statistics from logged metrics"""
        if not self.metrics_buffer:
            return {}

        metrics_list = list(self.metrics_buffer)

        cpu_values = [m['cpu_percent'] for m in metrics_list]
        memory_values = [m['memory_percent'] for m in metrics_list]

        return {
            'total_entries': len(metrics_list),
            'time_range': {
                'start': metrics_list[0]['timestamp'],
                'end': metrics_list[-1]['timestamp']
            },
            'cpu': {
                'avg': round(sum(cpu_values) / len(cpu_values), 2),
                'min': round(min(cpu_values), 2),
                'max': round(max(cpu_values), 2)
            },
            'memory': {
                'avg': round(sum(memory_values) / len(memory_values), 2),
                'min': round(min(memory_values), 2),
                'max': round(max(memory_values), 2)
            }
        }

    def clear_logs(self):
        """Clear the metrics buffer"""
        self.metrics_buffer.clear()
        return "Logs cleared successfully"

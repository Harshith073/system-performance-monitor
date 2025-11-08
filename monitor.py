"""
System Performance Monitor - Core monitoring module
Collects system metrics using psutil library
"""

import psutil
import time
from datetime import datetime
from typing import Dict, List, Any


class SystemMonitor:
    """Main system monitoring class that collects hardware and process metrics"""

    def __init__(self):
        self.cpu_count = psutil.cpu_count()
        self.cpu_count_logical = psutil.cpu_count(logical=True)

    def get_cpu_metrics(self) -> Dict[str, Any]:
        """Get CPU usage metrics"""
        cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
        cpu_freq = psutil.cpu_freq()

        return {
            'overall': psutil.cpu_percent(interval=0.1),
            'per_core': cpu_percent,
            'frequency': {
                'current': cpu_freq.current if cpu_freq else 0,
                'min': cpu_freq.min if cpu_freq else 0,
                'max': cpu_freq.max if cpu_freq else 0
            },
            'count': {
                'physical': self.cpu_count,
                'logical': self.cpu_count_logical
            }
        }

    def get_memory_metrics(self) -> Dict[str, Any]:
        """Get RAM usage metrics"""
        memory = psutil.virtual_memory()
        swap = psutil.swap_memory()

        return {
            'total': memory.total,
            'available': memory.available,
            'used': memory.used,
            'percent': memory.percent,
            'swap': {
                'total': swap.total,
                'used': swap.used,
                'free': swap.free,
                'percent': swap.percent
            }
        }

    def get_disk_metrics(self) -> Dict[str, Any]:
        """Get disk I/O and usage metrics"""
        disk_io = psutil.disk_io_counters()
        disk_partitions = psutil.disk_partitions()

        partitions_info = []
        for partition in disk_partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                partitions_info.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'fstype': partition.fstype,
                    'total': usage.total,
                    'used': usage.used,
                    'free': usage.free,
                    'percent': usage.percent
                })
            except PermissionError:
                continue

        return {
            'io': {
                'read_count': disk_io.read_count,
                'write_count': disk_io.write_count,
                'read_bytes': disk_io.read_bytes,
                'write_bytes': disk_io.write_bytes,
                'read_time': disk_io.read_time,
                'write_time': disk_io.write_time
            },
            'partitions': partitions_info
        }

    def get_network_metrics(self) -> Dict[str, Any]:
        """Get network I/O metrics"""
        net_io = psutil.net_io_counters()

        return {
            'bytes_sent': net_io.bytes_sent,
            'bytes_recv': net_io.bytes_recv,
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv,
            'errin': net_io.errin,
            'errout': net_io.errout,
            'dropin': net_io.dropin,
            'dropout': net_io.dropout
        }

    def get_process_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get list of top processes by CPU and memory usage"""
        processes = []

        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
            try:
                pinfo = proc.info
                pinfo['cpu_percent'] = proc.cpu_percent(interval=0.1)
                pinfo['memory_percent'] = proc.memory_percent()
                processes.append(pinfo)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        # Sort by CPU usage
        processes_by_cpu = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:limit]

        # Sort by memory usage
        processes_by_memory = sorted(processes, key=lambda x: x['memory_percent'], reverse=True)[:limit]

        return {
            'by_cpu': processes_by_cpu,
            'by_memory': processes_by_memory,
            'total_count': len(processes)
        }

    def get_system_info(self) -> Dict[str, Any]:
        """Get general system information"""
        boot_time = datetime.fromtimestamp(psutil.boot_time())

        return {
            'boot_time': boot_time.strftime('%Y-%m-%d %H:%M:%S'),
            'uptime': str(datetime.now() - boot_time).split('.')[0],
            'platform': {
                'system': psutil.LINUX if hasattr(psutil, 'LINUX') else 'Unknown',
            }
        }

    def get_all_metrics(self) -> Dict[str, Any]:
        """Get all system metrics in one call"""
        return {
            'timestamp': datetime.now().isoformat(),
            'cpu': self.get_cpu_metrics(),
            'memory': self.get_memory_metrics(),
            'disk': self.get_disk_metrics(),
            'network': self.get_network_metrics(),
            'processes': self.get_process_list(),
            'system_info': self.get_system_info()
        }


if __name__ == '__main__':
    # Test the monitor
    monitor = SystemMonitor()
    metrics = monitor.get_all_metrics()

    import json
    print(json.dumps(metrics, indent=2))

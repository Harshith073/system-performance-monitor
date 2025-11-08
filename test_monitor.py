"""
Test script to verify the system monitor functionality
"""

import sys
import json

def test_monitor():
    """Test the SystemMonitor class"""
    print("Testing System Monitor...")
    print("-" * 50)

    try:
        from monitor import SystemMonitor
        monitor = SystemMonitor()

        print("✓ SystemMonitor imported successfully")

        # Test individual metric methods
        print("\nTesting CPU metrics...")
        cpu_metrics = monitor.get_cpu_metrics()
        assert 'overall' in cpu_metrics
        assert 'per_core' in cpu_metrics
        print(f"✓ CPU Overall: {cpu_metrics['overall']}%")
        print(f"✓ CPU Cores: {len(cpu_metrics['per_core'])}")

        print("\nTesting Memory metrics...")
        memory_metrics = monitor.get_memory_metrics()
        assert 'total' in memory_metrics
        assert 'percent' in memory_metrics
        print(f"✓ Memory Usage: {memory_metrics['percent']}%")
        print(f"✓ Memory Total: {memory_metrics['total'] / (1024**3):.2f} GB")

        print("\nTesting Disk metrics...")
        disk_metrics = monitor.get_disk_metrics()
        assert 'io' in disk_metrics
        assert 'partitions' in disk_metrics
        print(f"✓ Disk Partitions: {len(disk_metrics['partitions'])}")

        print("\nTesting Network metrics...")
        network_metrics = monitor.get_network_metrics()
        assert 'bytes_sent' in network_metrics
        assert 'bytes_recv' in network_metrics
        print(f"✓ Network Sent: {network_metrics['bytes_sent'] / (1024**2):.2f} MB")

        print("\nTesting Process list...")
        processes = monitor.get_process_list()
        assert 'by_cpu' in processes
        assert 'by_memory' in processes
        print(f"✓ Total Processes: {processes['total_count']}")
        print(f"✓ Top CPU Process: {processes['by_cpu'][0]['name']}")

        print("\nTesting System info...")
        system_info = monitor.get_system_info()
        assert 'boot_time' in system_info
        assert 'uptime' in system_info
        print(f"✓ System Uptime: {system_info['uptime']}")

        print("\nTesting get_all_metrics...")
        all_metrics = monitor.get_all_metrics()
        assert 'cpu' in all_metrics
        assert 'memory' in all_metrics
        assert 'disk' in all_metrics
        assert 'network' in all_metrics
        assert 'processes' in all_metrics
        print("✓ All metrics retrieved successfully")

        print("\n" + "=" * 50)
        print("✓ ALL TESTS PASSED!")
        print("=" * 50)

        return True

    except Exception as e:
        print(f"\n✗ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_logger():
    """Test the MetricsLogger class"""
    print("\n\nTesting Metrics Logger...")
    print("-" * 50)

    try:
        from logger import MetricsLogger
        from monitor import SystemMonitor

        logger = MetricsLogger(log_file='logs/test_metrics.log', max_entries=10)
        monitor = SystemMonitor()

        print("✓ MetricsLogger imported successfully")

        # Test logging
        print("\nTesting metric logging...")
        metrics = monitor.get_all_metrics()
        logger.log_metrics(metrics)
        print("✓ Metrics logged successfully")

        # Test getting recent metrics
        print("\nTesting recent metrics retrieval...")
        recent = logger.get_recent_metrics(count=5)
        assert len(recent) >= 1
        print(f"✓ Retrieved {len(recent)} recent entries")

        # Test statistics
        print("\nTesting statistics...")
        stats = logger.get_statistics()
        if stats:
            assert 'cpu' in stats
            print(f"✓ CPU Average: {stats['cpu']['avg']}%")

        print("\n" + "=" * 50)
        print("✓ LOGGER TESTS PASSED!")
        print("=" * 50)

        return True

    except Exception as e:
        print(f"\n✗ LOGGER TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    print("System Performance Monitor - Test Suite")
    print("=" * 50)

    # Check Python version
    print(f"\nPython Version: {sys.version}")

    # Check dependencies
    print("\nChecking dependencies...")
    try:
        import psutil
        print(f"✓ psutil version: {psutil.__version__}")
    except ImportError:
        print("✗ psutil not installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    try:
        import flask
        print(f"✓ Flask version: {flask.__version__}")
    except ImportError:
        print("✗ Flask not installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    try:
        import flask_socketio
        print(f"✓ Flask-SocketIO installed")
    except ImportError:
        print("✗ Flask-SocketIO not installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    # Run tests
    monitor_passed = test_monitor()
    logger_passed = test_logger()

    # Summary
    print("\n\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    print(f"Monitor Tests: {'✓ PASSED' if monitor_passed else '✗ FAILED'}")
    print(f"Logger Tests: {'✓ PASSED' if logger_passed else '✗ FAILED'}")

    if monitor_passed and logger_passed:
        print("\n✓ All tests passed! The application is ready to run.")
        print("\nTo start the application, run:")
        print("  python app.py")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        sys.exit(1)

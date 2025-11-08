// System Performance Monitor - Main JavaScript
// Handles real-time updates, charts, and user interactions

// Socket.IO connection
const socket = io.connect('http://' + document.domain + ':' + location.port + '/monitor');

// Chart configurations
const chartConfig = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
        legend: {
            display: false
        }
    },
    scales: {
        y: {
            beginAtZero: true,
            max: 100
        }
    },
    animation: {
        duration: 300
    }
};

// Initialize charts
let cpuChart, memoryChart, diskChart, networkChart, cpuCoresChart;

// Data history for charts
const maxDataPoints = 30;
const timeLabels = [];
const cpuHistory = [];
const memoryHistory = [];
const diskReadHistory = [];
const diskWriteHistory = [];
const networkSentHistory = [];
const networkRecvHistory = [];

// Initialize all charts
function initCharts() {
    // CPU Chart
    const cpuCtx = document.getElementById('cpu-chart').getContext('2d');
    cpuChart = new Chart(cpuCtx, {
        type: 'line',
        data: {
            labels: timeLabels,
            datasets: [{
                label: 'CPU %',
                data: cpuHistory,
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: chartConfig
    });

    // Memory Chart
    const memoryCtx = document.getElementById('memory-chart').getContext('2d');
    memoryChart = new Chart(memoryCtx, {
        type: 'line',
        data: {
            labels: timeLabels,
            datasets: [{
                label: 'Memory %',
                data: memoryHistory,
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: chartConfig
    });

    // Disk I/O Chart
    const diskCtx = document.getElementById('disk-chart').getContext('2d');
    diskChart = new Chart(diskCtx, {
        type: 'line',
        data: {
            labels: timeLabels,
            datasets: [
                {
                    label: 'Read MB/s',
                    data: diskReadHistory,
                    borderColor: '#f59e0b',
                    backgroundColor: 'rgba(245, 158, 11, 0.1)',
                    fill: true,
                    tension: 0.4
                },
                {
                    label: 'Write MB/s',
                    data: diskWriteHistory,
                    borderColor: '#ef4444',
                    backgroundColor: 'rgba(239, 68, 68, 0.1)',
                    fill: true,
                    tension: 0.4
                }
            ]
        },
        options: {
            ...chartConfig,
            plugins: {
                legend: {
                    display: true
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });

    // Network I/O Chart
    const networkCtx = document.getElementById('network-chart').getContext('2d');
    networkChart = new Chart(networkCtx, {
        type: 'line',
        data: {
            labels: timeLabels,
            datasets: [
                {
                    label: 'Sent MB/s',
                    data: networkSentHistory,
                    borderColor: '#8b5cf6',
                    backgroundColor: 'rgba(139, 92, 246, 0.1)',
                    fill: true,
                    tension: 0.4
                },
                {
                    label: 'Received MB/s',
                    data: networkRecvHistory,
                    borderColor: '#06b6d4',
                    backgroundColor: 'rgba(6, 182, 212, 0.1)',
                    fill: true,
                    tension: 0.4
                }
            ]
        },
        options: {
            ...chartConfig,
            plugins: {
                legend: {
                    display: true
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });

    // CPU Cores Chart
    const cpuCoresCtx = document.getElementById('cpu-cores-chart').getContext('2d');
    cpuCoresChart = new Chart(cpuCoresCtx, {
        type: 'bar',
        data: {
            labels: [],
            datasets: [{
                label: 'CPU Usage %',
                data: [],
                backgroundColor: 'rgba(102, 126, 234, 0.7)',
                borderColor: '#667eea',
                borderWidth: 2
            }]
        },
        options: {
            ...chartConfig,
            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}

// Socket.IO event handlers
socket.on('connect', function() {
    console.log('Connected to server');
    document.getElementById('connection-status').textContent = 'Connected';
    document.getElementById('connection-status').className = 'status-connected';
});

socket.on('disconnect', function() {
    console.log('Disconnected from server');
    document.getElementById('connection-status').textContent = 'Disconnected';
    document.getElementById('connection-status').className = 'status-disconnected';
});

socket.on('metrics_update', function(data) {
    updateDashboard(data);
});

// Store previous values for rate calculation
let prevDiskRead = 0;
let prevDiskWrite = 0;
let prevNetworkSent = 0;
let prevNetworkRecv = 0;

// Update dashboard with new metrics
function updateDashboard(metrics) {
    // Update last update time
    const now = new Date();
    document.getElementById('last-update').textContent =
        `Last Update: ${now.toLocaleTimeString()}`;

    // Update system info
    document.getElementById('system-uptime').textContent = metrics.system_info.uptime;
    document.getElementById('boot-time').textContent = metrics.system_info.boot_time;
    document.getElementById('cpu-cores').textContent =
        `${metrics.cpu.count.physical} Physical / ${metrics.cpu.count.logical} Logical`;
    document.getElementById('process-count').textContent = metrics.processes.total_count;

    // Update CPU metrics
    const cpuPercent = metrics.cpu.overall.toFixed(1);
    document.getElementById('cpu-percent').textContent = `${cpuPercent}%`;
    document.getElementById('cpu-freq').textContent =
        `${metrics.cpu.frequency.current.toFixed(0)} MHz`;
    document.getElementById('cpu-physical').textContent = metrics.cpu.count.physical;
    document.getElementById('cpu-logical').textContent = metrics.cpu.count.logical;

    // Update memory metrics
    const memoryPercent = metrics.memory.percent.toFixed(1);
    document.getElementById('memory-percent').textContent = `${memoryPercent}%`;
    document.getElementById('memory-used').textContent =
        `${(metrics.memory.used / (1024**3)).toFixed(2)} GB`;
    document.getElementById('memory-total').textContent =
        `${(metrics.memory.total / (1024**3)).toFixed(2)} GB`;
    document.getElementById('memory-available').textContent =
        `${(metrics.memory.available / (1024**3)).toFixed(2)} GB`;

    // Calculate disk I/O rates
    const diskReadMB = metrics.disk.io.read_bytes / (1024**2);
    const diskWriteMB = metrics.disk.io.write_bytes / (1024**2);
    const diskReadRate = prevDiskRead > 0 ? diskReadMB - prevDiskRead : 0;
    const diskWriteRate = prevDiskWrite > 0 ? diskWriteMB - prevDiskWrite : 0;
    prevDiskRead = diskReadMB;
    prevDiskWrite = diskWriteMB;

    document.getElementById('disk-read').textContent =
        `${diskReadMB.toFixed(2)} MB`;
    document.getElementById('disk-write').textContent =
        `${diskWriteMB.toFixed(2)} MB`;

    // Update disk partitions
    updateDiskPartitions(metrics.disk.partitions);

    // Calculate network I/O rates
    const networkSentMB = metrics.network.bytes_sent / (1024**2);
    const networkRecvMB = metrics.network.bytes_recv / (1024**2);
    const networkSentRate = prevNetworkSent > 0 ? networkSentMB - prevNetworkSent : 0;
    const networkRecvRate = prevNetworkRecv > 0 ? networkRecvMB - prevNetworkRecv : 0;
    prevNetworkSent = networkSentMB;
    prevNetworkRecv = networkRecvMB;

    document.getElementById('network-sent').textContent =
        `${networkSentMB.toFixed(2)} MB`;
    document.getElementById('network-recv').textContent =
        `${networkRecvMB.toFixed(2)} MB`;

    // Update chart data
    const timeLabel = now.toLocaleTimeString();
    timeLabels.push(timeLabel);
    cpuHistory.push(cpuPercent);
    memoryHistory.push(memoryPercent);
    diskReadHistory.push(Math.max(0, diskReadRate));
    diskWriteHistory.push(Math.max(0, diskWriteRate));
    networkSentHistory.push(Math.max(0, networkSentRate));
    networkRecvHistory.push(Math.max(0, networkRecvRate));

    // Keep only last maxDataPoints
    if (timeLabels.length > maxDataPoints) {
        timeLabels.shift();
        cpuHistory.shift();
        memoryHistory.shift();
        diskReadHistory.shift();
        diskWriteHistory.shift();
        networkSentHistory.shift();
        networkRecvHistory.shift();
    }

    // Update charts
    cpuChart.update();
    memoryChart.update();
    diskChart.update();
    networkChart.update();

    // Update CPU cores chart
    updateCpuCoresChart(metrics.cpu.per_core);

    // Update process tables
    updateProcessTable('processes-cpu', metrics.processes.by_cpu);
    updateProcessTable('processes-memory', metrics.processes.by_memory);
}

// Update disk partitions display
function updateDiskPartitions(partitions) {
    const container = document.getElementById('disk-partitions');
    container.innerHTML = '';

    partitions.slice(0, 3).forEach(partition => {
        const div = document.createElement('div');
        div.className = 'partition-item';
        div.innerHTML = `
            <strong>${partition.mountpoint}</strong> (${partition.fstype})<br>
            ${(partition.used / (1024**3)).toFixed(2)} GB / ${(partition.total / (1024**3)).toFixed(2)} GB
            (${partition.percent.toFixed(1)}%)
        `;
        container.appendChild(div);
    });
}

// Update CPU cores chart
function updateCpuCoresChart(perCore) {
    cpuCoresChart.data.labels = perCore.map((_, i) => `Core ${i}`);
    cpuCoresChart.data.datasets[0].data = perCore;
    cpuCoresChart.update();
}

// Update process table
function updateProcessTable(tableId, processes) {
    const tbody = document.querySelector(`#${tableId} tbody`);
    tbody.innerHTML = '';

    processes.slice(0, 10).forEach(proc => {
        const row = tbody.insertRow();
        row.innerHTML = `
            <td>${proc.pid}</td>
            <td>${proc.name}</td>
            <td>${tableId.includes('cpu') ?
                proc.cpu_percent.toFixed(1) :
                proc.memory_percent.toFixed(1)}%</td>
            <td>${proc.status}</td>
        `;
    });
}

// Configuration update
async function updateConfig() {
    const refreshInterval = document.getElementById('refresh-interval').value;
    const enableLogging = document.getElementById('enable-logging').checked;

    try {
        const response = await fetch('/api/config', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                refresh_interval: refreshInterval,
                enable_logging: enableLogging
            })
        });

        const result = await response.json();
        alert('Configuration updated! Please refresh the page for changes to take effect.');
    } catch (error) {
        alert('Error updating configuration: ' + error);
    }
}

// Export functions
async function exportCSV() {
    try {
        window.location.href = '/api/export/csv';
    } catch (error) {
        alert('Error exporting to CSV: ' + error);
    }
}

async function exportJSON() {
    try {
        window.location.href = '/api/export/json';
    } catch (error) {
        alert('Error exporting to JSON: ' + error);
    }
}

// Clear logs
async function clearLogs() {
    if (!confirm('Are you sure you want to clear all logs?')) {
        return;
    }

    try {
        const response = await fetch('/api/clear_logs', {
            method: 'POST'
        });
        const result = await response.json();
        alert(result.message);
    } catch (error) {
        alert('Error clearing logs: ' + error);
    }
}

// Show statistics
async function showStatistics() {
    try {
        const response = await fetch('/api/statistics');
        const stats = await response.json();

        const display = document.getElementById('statistics-display');

        if (Object.keys(stats).length === 0) {
            display.innerHTML = '<p>No statistics available yet.</p>';
        } else {
            display.innerHTML = `
                <p><strong>Total Entries:</strong> ${stats.total_entries}</p>
                <p><strong>Time Range:</strong> ${stats.time_range.start} to ${stats.time_range.end}</p>
                <h4 style="margin-top: 15px; color: #667eea;">CPU Statistics</h4>
                <p><strong>Average:</strong> ${stats.cpu.avg}%</p>
                <p><strong>Min:</strong> ${stats.cpu.min}%</p>
                <p><strong>Max:</strong> ${stats.cpu.max}%</p>
                <h4 style="margin-top: 15px; color: #667eea;">Memory Statistics</h4>
                <p><strong>Average:</strong> ${stats.memory.avg}%</p>
                <p><strong>Min:</strong> ${stats.memory.min}%</p>
                <p><strong>Max:</strong> ${stats.memory.max}%</p>
            `;
        }

        display.classList.add('active');
    } catch (error) {
        alert('Error fetching statistics: ' + error);
    }
}

// Initialize on page load
window.addEventListener('load', function() {
    initCharts();
});

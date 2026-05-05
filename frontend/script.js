const API_BASE = window.location.protocol === 'file:' ? 'http://localhost:8000' : '';

document.addEventListener('DOMContentLoaded', () => {
    // Determine if we are on dashboard
    const isDashboard = document.getElementById('video-feed') !== null;
    if (!isDashboard) return;

    const startBtn = document.getElementById('start-detection-btn');
    const stopBtn = document.getElementById('stop-detection-btn');
    const videoFeed = document.getElementById('video-feed');
    const currentStatusEl = document.getElementById('current-status');
    const attendanceBody = document.getElementById('attendance-body');

    let refreshInterval = null;

    // Start Detection
    startBtn.addEventListener('click', async () => {
        try {
            const res = await fetch(`${API_BASE}/start`, { method: 'POST' });
            const data = await res.json().catch(() => ({}));
            if (!res.ok) {
                const message = data.detail || 'Failed to start detection.';
                updateStatusBadge(message, 'status-offline');
                alert(message);
                return;
            }
            videoFeed.src = `${API_BASE}/video_feed`;
            startPolling();
            updateStatusBadge('No Face Detected', 'status-none');
        } catch (err) {
            console.error("Error starting detection:", err);
            alert("Failed to connect to backend.");
        }
    });

    // Stop Detection
    stopBtn.addEventListener('click', async () => {
        try {
            const res = await fetch(`${API_BASE}/stop`, { method: 'POST' });
            if (res.ok) {
                videoFeed.src = '';
                stopPolling();
                updateStatusBadge('System Offline', 'status-offline');
            }
        } catch (err) {
            console.error("Error stopping detection:", err);
        }
    });

    function startPolling() {
        if (refreshInterval) clearInterval(refreshInterval);
        refreshInterval = setInterval(async () => {
            await fetchStatus();
            await fetchAttendance();
        }, 2000); // 2 seconds
    }

    function stopPolling() {
        if (refreshInterval) clearInterval(refreshInterval);
        refreshInterval = null;
    }

    function updateStatusBadge(text, className) {
        currentStatusEl.textContent = text;
        currentStatusEl.className = `status-badge ${className}`;
    }

    async function fetchStatus() {
        try {
            const res = await fetch(`${API_BASE}/status`);
            const data = await res.json();
            
            if (!data.is_running) {
                updateStatusBadge('System Offline', 'status-offline');
                document.getElementById('val-occupancy').textContent = '0';
                document.getElementById('val-total').textContent = '0';
                document.getElementById('val-engagement').textContent = '0%';
                document.getElementById('progress-engagement').style.width = '0%';
                
                document.getElementById('val-zone-front').textContent = '0';
                document.getElementById('val-zone-mid').textContent = '0';
                document.getElementById('val-zone-back').textContent = '0';
                
                document.getElementById('val-restlessness').textContent = '0.0';
                document.getElementById('progress-restlessness').style.width = '0%';
                return;
            }

            // Update Status Badge
            if (data.status.includes('Present')) {
                updateStatusBadge(data.status, 'status-present');
            } else if (data.status.includes('Detecting')) {
                updateStatusBadge(data.status, 'status-detected');
            } else {
                updateStatusBadge('No Face Detected', 'status-none');
            }
            
            // Update Metrics
            document.getElementById('val-occupancy').textContent = data.occupancy || 0;
            document.getElementById('val-total').textContent = data.total_logged || 0;
            
            const engagement = data.engagement_score || 0;
            document.getElementById('val-engagement').textContent = `${engagement}%`;
            
            const progressBar = document.getElementById('progress-engagement');
            progressBar.style.width = `${engagement}%`;
            if (engagement >= 75) {
                progressBar.style.backgroundColor = 'var(--success-color)';
            } else if (engagement >= 40) {
                progressBar.style.backgroundColor = 'var(--warning-color)';
            } else {
                progressBar.style.backgroundColor = 'var(--danger-color)';
            }
            
            if (data.zonal_distribution) {
                document.getElementById('val-zone-front').textContent = data.zonal_distribution.Front || 0;
                document.getElementById('val-zone-mid').textContent = data.zonal_distribution.Middle || 0;
                document.getElementById('val-zone-back').textContent = data.zonal_distribution.Back || 0;
            }

            const restlessness = data.avg_restlessness || 0;
            document.getElementById('val-restlessness').textContent = restlessness.toFixed(1);
            
            const resProgress = document.getElementById('progress-restlessness');
            const resPercent = Math.min(100, (restlessness / 10.0) * 100);
            resProgress.style.width = `${resPercent}%`;
            
            if (restlessness > 5.0) {
                resProgress.style.backgroundColor = 'var(--danger-color)';
            } else if (restlessness > 2.0) {
                resProgress.style.backgroundColor = 'var(--warning-color)';
            } else {
                resProgress.style.backgroundColor = 'var(--success-color)';
            }

        } catch (err) {
            console.error("Error fetching status:", err);
            updateStatusBadge('System Offline', 'status-offline');
        }
    }

    async function fetchAttendance() {
        try {
            const res = await fetch(`${API_BASE}/attendance`);
            const data = await res.json();
            
            attendanceBody.innerHTML = '';
            
            data.forEach(log => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${new Date(log.timestamp).toLocaleString()}</td>
                    <td><strong>${log.student_id}</strong></td>
                    <td><span class="status-badge ${log.status === 'Entered' ? 'status-present' : 'status-none'}">${log.status}</span></td>
                `;
                attendanceBody.appendChild(tr);
            });
        } catch (err) {
            console.error("Error fetching attendance:", err);
        }
    }
});

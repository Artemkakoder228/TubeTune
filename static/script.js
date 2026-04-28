document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('download-form');
    const urlInput = document.getElementById('url-input');
    const btn = document.getElementById('download-btn');
    const btnText = btn.querySelector('.btn-text');
    const loader = document.getElementById('btn-loader');
    const statusMsg = document.getElementById('status-message');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const url = urlInput.value.trim();
        if (!url) return;

        // Set Loading State
        setLoadingState(true);
        showMessage('Processing video... This may take a minute for high quality.', 'info');

        try {
            // Step 1: Send URL to backend for processing
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Failed to process video');
            }

            // Step 2: Download the processed file
            showMessage('Video processed! Starting download...', 'success');
            
            // Trigger actual file download
            const fileUrl = `/api/file/${data.filename}`;
            const a = document.createElement('a');
            a.href = fileUrl;
            a.download = data.filename; // You can set a default name if you want
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);

            setTimeout(() => {
                showMessage('Download complete! Enjoy your MP4.', 'success');
                setLoadingState(false);
                urlInput.value = '';
            }, 1000);

        } catch (error) {
            showMessage(error.message, 'error');
            setLoadingState(false);
        }
    });

    function setLoadingState(isLoading) {
        if (isLoading) {
            btn.disabled = true;
            btnText.style.display = 'none';
            loader.style.display = 'block';
        } else {
            btn.disabled = false;
            btnText.style.display = 'block';
            loader.style.display = 'none';
        }
    }

    function showMessage(msg, type) {
        statusMsg.textContent = msg;
        statusMsg.className = `status-message ${type}`;
    }
});

document.addEventListener('DOMContentLoaded', () => {
  const extractBtn = document.getElementById('extractBtn');
  const resultDiv = document.getElementById('result');

  extractBtn.addEventListener('click', () => {
    resultDiv.textContent = 'Extracting alt texts and image URLs...';

    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
      chrome.scripting.executeScript({
        target: { tabId: tabs[0].id },
        function: () => {
          function extractFromDoc(doc) {
            const imgs = Array.from(doc.querySelectorAll('img'));
            return imgs.map(img => ({
              alt: img.alt || '(no alt text)',
              src: img.src || '(no src)'
            }));
          }

          function extractFromAllFrames(doc = document) {
            let results = extractFromDoc(doc);
            const iframes = Array.from(doc.querySelectorAll('iframe'));
            for (const iframe of iframes) {
              try {
                if (iframe.contentDocument) {
                  results = results.concat(extractFromAllFrames(iframe.contentDocument));
                }
              } catch (e) {
                // Cross-origin iframe, ignore
              }
            }
            return results;
          }

          return extractFromAllFrames();
        }
      }, (results) => {
        if (chrome.runtime.lastError) {
          resultDiv.textContent = 'Error: ' + chrome.runtime.lastError.message;
          return;
        }
        if (!results || !results[0] || results[0].result.length === 0) {
          resultDiv.textContent = 'No images found on this page.';
          return;
        }

        const images = results[0].result;

        // Build HTML table string
        let html = `<p>Total images: ${images.length}</p>`;
        html += `<table border="1" cellspacing="0" cellpadding="5" style="border-collapse: collapse; width: 100%;">`;
        html += `<thead><tr><th>S.No.</th><th>Image URL</th><th>Alt Text</th></tr></thead><tbody>`;
        images.forEach((item, index) => {
          // Escape HTML entities to avoid injection issues
          const srcEsc = item.src.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
          const altEsc = item.alt.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
          html += `<tr><td>${index + 1}</td><td><a href="${srcEsc}" target="_blank" rel="noopener noreferrer">${srcEsc}</a></td><td>${altEsc}</td></tr>`;
        });
        html += `</tbody></table>`;

        resultDiv.innerHTML = html;
      });
    });
  });
});

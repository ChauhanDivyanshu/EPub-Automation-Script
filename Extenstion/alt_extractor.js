const altTextsContainer = document.getElementById('altTexts');

chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
  chrome.scripting.executeScript({
    target: { tabId: tabs[0].id },
    function: () => {
      return Array.from(document.querySelectorAll('img')).map(img => img.alt || '(no alt text)');
    },
  }, (results) => {
    if (chrome.runtime.lastError || !results || !results[0]) {
      altTextsContainer.textContent = 'Failed to extract alt texts.';
      return;
    }
    const altTexts = results[0].result;
    const numberedAltTexts = altTexts.map((alt, index) => `${index + 1}. ${alt}`);
    altTextsContainer.textContent = numberedAltTexts.join('\n');
  });
});

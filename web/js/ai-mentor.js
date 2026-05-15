/* ============================================
   CodeArena - AI Mentor UI
   ============================================ */

const AIMentor = (() => {
  let _isOpen = false;
  let _currentHintLevel = 0;
  let _currentChallengeId = null;
  let _hints = [];
  let _isLoading = false;

  function open() {
    _isOpen = true;
    _updatePanel();
    document.getElementById('aiMentorOverlay').classList.add('active');
    document.getElementById('aiMentorPanel').classList.add('active');
  }

  function close() {
    _isOpen = false;
    document.getElementById('aiMentorOverlay').classList.remove('active');
    document.getElementById('aiMentorPanel').classList.remove('active');
  }

  function toggle() {
    if (_isOpen) {
      close();
    } else {
      open();
    }
  }

  function _updatePanel() {
    const body = document.getElementById('aiMentorBody');
    if (!body) return;

    if (_isLoading) {
      body.innerHTML = `
        <div class="loading-overlay" style="min-height: 200px;">
          <div class="spinner spinner-lg"></div>
          <span class="loading-text">${App.t('ai.thinking')}</span>
        </div>
      `;
      return;
    }

    if (!_hints.length && !body.querySelector('.ai-mentor-content')) {
      body.innerHTML = `
        <div class="ai-mentor-placeholder">
          <div class="ai-mentor-icon">&#129302;</div>
          <p>${App.t('ai.placeholder')}</p>
          <p style="font-size: 0.8rem;">${App.t('ai.actions')}</p>
        </div>
      `;
    }
  }

  async function reviewCode() {
    if (_isLoading) return;

    const code = EditorManager.getCode();
    const language = EditorManager.getLanguage();

    if (!code.trim()) {
      App.showToast(App.t('ai.noCode'), 'warning');
      return;
    }

    _isLoading = true;
    _updatePanel();

    try {
      const response = await API.aiReview(code, language);
      _showContent(response.review);
    } catch (err) {
      _showError(err.message);
      App.showToast(App.t('ai.error'), 'error');
    } finally {
      _isLoading = false;
    }
  }

  async function showHints(challengeId) {
    _currentChallengeId = challengeId;

    if (!_isOpen) {
      open();
    }

    _currentHintLevel++;
    _isLoading = true;
    _updatePanel();

    try {
      const response = await API.aiHint(challengeId, _currentHintLevel);
      _hints.push({
        level: response.hint_level,
        text: response.hint,
        total: response.total_hints || 0,
      });
      _renderHints();
    } catch (err) {
      _showError(err.message);
    } finally {
      _isLoading = false;
    }
  }

  async function getHint() {
    if (_isLoading) return;

    // Try to get challenge ID from current URL
    const hash = window.location.hash;
    const match = hash.match(/#\/challenge\/(.+)/);
    const challengeId = match ? match[1] : _currentChallengeId;

    if (!challengeId) {
      App.showToast(App.t('ai.noChallenge'), 'warning');
      return;
    }

    await showHints(challengeId);
  }

  async function explainError() {
    if (_isLoading) return;

    const code = EditorManager.getCode();
    const lastError = ExecutionManager.getLastError();

    if (!code.trim()) {
      App.showToast(App.t('ai.noCode'), 'warning');
      return;
    }

    if (!lastError) {
      App.showToast(App.t('ai.noError'), 'info');
      return;
    }

    _isLoading = true;
    _updatePanel();

    try {
      const response = await API.aiExplain(code, lastError);
      _showContent(response.explanation);
    } catch (err) {
      _showError(err.message);
    } finally {
      _isLoading = false;
    }
  }

  function _showContent(markdown) {
    const body = document.getElementById('aiMentorBody');
    if (!body) return;

    const html = _parseMarkdown(markdown);
    body.innerHTML = `<div class="ai-mentor-content animate-fade-in">${html}</div>`;
  }

  function _showError(message) {
    const body = document.getElementById('aiMentorBody');
    if (!body) return;

    body.innerHTML = `
      <div class="ai-mentor-content animate-fade-in">
        <div class="warning-block">
          <strong>${App.t('ai.errorTitle')}</strong>
          <p>${_escapeHtml(message)}</p>
        </div>
      </div>
    `;
  }

  function _renderHints() {
    const body = document.getElementById('aiMentorBody');
    if (!body) return;

    let html = '<div class="hint-container">';

    _hints.forEach((hint, index) => {
      const isRevealed = true; // All fetched hints are revealed
      html += `
        <div class="hint-item">
          <div class="hint-header" onclick="AIMentor._toggleHint(${index})">
            <span>${App.t('ai.hintLabel')} ${hint.level}/${hint.total}</span>
            <span class="hint-lock">${isRevealed ? '&#9660;' : '&#128274;'}</span>
          </div>
          <div class="hint-body ${isRevealed ? 'revealed' : ''}" id="hintBody_${index}">
            <p>${_escapeHtml(hint.text)}</p>
          </div>
        </div>
      `;
    });

    html += '</div>';

    // Show "Get next hint" button if more hints available
    const lastHint = _hints[_hints.length - 1];
    if (lastHint && lastHint.level < lastHint.total) {
      html += `
        <button class="btn btn-outline btn-sm mt-2" onclick="AIMentor.getHint()" style="width: 100%;">
          ${App.t('ai.nextHint')} &#128161;
        </button>
      `;
    } else if (lastHint && lastHint.level >= lastHint.total) {
      html += `<p class="text-muted mt-2" style="text-align: center; font-size: 0.8rem;">${App.t('ai.noMoreHints')}</p>`;
    }

    body.innerHTML = html;
  }

  function _toggleHint(index) {
    const body = document.getElementById(`hintBody_${index}`);
    if (!body) return;
    body.classList.toggle('revealed');
  }

  function _parseMarkdown(text) {
    if (!text) return '';

    let html = _escapeHtml(text);

    // Headers
    html = html.replace(/^### (.+)$/gm, '<h4>$1</h4>');
    html = html.replace(/^## (.+)$/gm, '<h3>$1</h3>');
    html = html.replace(/^# (.+)$/gm, '<h2>$1</h2>');

    // Bold and italic
    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');

    // Code blocks
    html = html.replace(/```(\w+)?\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>');

    // Inline code
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');

    // Lists
    html = html.replace(/^\d+\.\s+(.+)$/gm, '<li>$1</li>');
    html = html.replace(/^-\s+(.+)$/gm, '<li>$1</li>');

    // Wrap consecutive <li> in <ul>
    html = html.replace(/((?:<li>.*<\/li>\n?)+)/g, '<ul>$1</ul>');

    // Paragraphs
    html = html.replace(/\n\n/g, '</p><p>');
    html = '<p>' + html + '</p>';

    // Clean up empty paragraphs
    html = html.replace(/<p>\s*<\/p>/g, '');
    html = html.replace(/<p>\s*(<h[234]>)/g, '$1');
    html = html.replace(/(<\/h[234]>)\s*<\/p>/g, '$1');
    html = html.replace(/<p>\s*(<pre>)/g, '$1');
    html = html.replace(/(<\/pre>)\s*<\/p>/g, '$1');
    html = html.replace(/<p>\s*(<ul>)/g, '$1');
    html = html.replace(/(<\/ul>)\s*<\/p>/g, '$1');

    // Custom blocks: <suggestion> and <warning>
    html = html.replace(/&lt;suggestion&gt;/g, '<div class="suggestion-block">');
    html = html.replace(/&lt;\/suggestion&gt;/g, '</div>');
    html = html.replace(/&lt;warning&gt;/g, '<div class="warning-block">');
    html = html.replace(/&lt;\/warning&gt;/g, '</div>');

    return html;
  }

  function _escapeHtml(str) {
    if (!str) return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
  }

  function resetHints() {
    _hints = [];
    _currentHintLevel = 0;
    _currentChallengeId = null;
  }

  function isOpen() {
    return _isOpen;
  }

  return {
    open,
    close,
    toggle,
    reviewCode,
    showHints,
    getHint,
    explainError,
    resetHints,
    isOpen,
    _toggleHint,
  };
})();

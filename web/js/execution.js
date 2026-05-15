/* ============================================
   CodeArena - Code Execution & Test Results
   ============================================ */

const ExecutionManager = (() => {
  let _isRunning = false;
  let _currentChallenge = null;
  let _lastError = null;

  async function runTests() {
    if (_isRunning || !EditorManager.isReady()) return;
    if (!_currentChallenge) {
      App.showToast('No challenge selected', 'warning');
      return;
    }

    _isRunning = true;
    _lastError = null;
    _updateRunButton(true);

    const code = EditorManager.getCode();
    const language = EditorManager.getLanguage();

    if (!code.trim()) {
      App.showToast('Please write some code first', 'warning');
      _isRunning = false;
      _updateRunButton(false);
      return;
    }

    _showResultsLoading();

    try {
      const response = await API.executeCode(code, language, _currentChallenge.test_cases, _currentChallenge.id);
      _displayResults(response);
    } catch (err) {
      _lastError = err.message;
      _displayError(err.message);
      App.showToast('Execution failed: ' + err.message, 'error');
    } finally {
      _isRunning = false;
      _updateRunButton(false);
    }
  }

  async function submit() {
    if (_isRunning || !EditorManager.isReady()) return;
    if (!_currentChallenge) {
      App.showToast('No challenge selected', 'warning');
      return;
    }

    _isRunning = true;
    _updateSubmitButton(true);

    const code = EditorManager.getCode();
    const language = EditorManager.getLanguage();

    if (!code.trim()) {
      App.showToast('Please write some code first', 'warning');
      _isRunning = false;
      _updateSubmitButton(false);
      return;
    }

    _showResultsLoading();

    try {
      // In mock mode, run all test cases
      if (API.isMockMode()) {
        const response = await API.executeCode(code, language, _currentChallenge.test_cases, _currentChallenge.id);
        _displayResults(response, true);

        const allPassed = response.passed_tests === response.total_tests;
        if (allPassed) {
          App.showToast('All test cases passed! Challenge completed!', 'success');
          // Mark as completed in local state
          _currentChallenge.completed = true;
        } else {
          App.showToast(`${response.passed_tests}/${response.total_tests} test cases passed`, 'warning');
        }
      } else {
        const response = await API.submitCode(code, language, _currentChallenge.id);
        _displayResults(response, true);
        if (response.accepted) {
          App.showToast('Solution accepted!', 'success');
        }
      }
    } catch (err) {
      _lastError = err.message;
      _displayError(err.message);
      App.showToast('Submission failed: ' + err.message, 'error');
    } finally {
      _isRunning = false;
      _updateSubmitButton(false);
    }
  }

  function _updateRunButton(running) {
    const btn = document.getElementById('runCodeBtn');
    if (!btn) return;
    if (running) {
      btn.disabled = true;
      btn.innerHTML = '<div class="spinner"></div> <span data-i18n="exec.running">Running...</span>';
    } else {
      btn.disabled = false;
      btn.innerHTML = '<span data-i18n="exec.run">Run Tests</span> <span class="kbd">Ctrl+Enter</span>';
    }
  }

  function _updateSubmitButton(running) {
    const btn = document.getElementById('submitCodeBtn');
    if (!btn) return;
    if (running) {
      btn.disabled = true;
      btn.innerHTML = '<div class="spinner"></div> <span data-i18n="exec.submitting">Submitting...</span>';
    } else {
      btn.disabled = false;
      btn.innerHTML = '<span data-i18n="exec.submit">Submit</span> <span class="kbd">Ctrl+Shift+Enter</span>';
    }
  }

  function _showResultsLoading() {
    const panel = document.getElementById('testResultsBody');
    if (!panel) return;
    panel.innerHTML = '<div class="loading-overlay"><div class="spinner"></div><span class="loading-text" data-i18n="exec.executing">Executing code...</span></div>';

    // Expand results panel
    const resultsPanel = document.getElementById('testResultsPanel');
    if (resultsPanel) {
      resultsPanel.classList.remove('hidden');
    }
    const toggle = document.getElementById('testResultsToggle');
    if (toggle) {
      toggle.classList.remove('collapsed');
    }
    const body = document.getElementById('testResultsBody');
    if (body) {
      body.style.maxHeight = 'none';
      body.style.overflow = 'visible';
    }

    // Auto-scroll to results
    setTimeout(() => {
      resultsPanel && resultsPanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
  }

  function _displayResults(response, isSubmit = false) {
    const panel = document.getElementById('testResultsBody');
    if (!panel) return;

    const allPassed = response.passed_tests === response.total_tests;
    const headerEl = document.getElementById('testResultsHeaderTitle');

    if (headerEl) {
      if (isSubmit) {
        headerEl.innerHTML = allPassed
          ? `<span class="text-success">${App.t('exec.accepted')}</span> ${response.passed_tests}/${response.total_tests}`
          : `<span class="text-danger">${App.t('exec.wrong')}</span> ${response.passed_tests}/${response.total_tests}`;
      } else {
        headerEl.textContent = `${App.t('exec.results')}: ${response.passed_tests}/${response.total_tests}`;
      }
    }

    let html = '';

    // Summary bar
    html += `<div style="margin-bottom: 12px; display: flex; align-items: center; gap: 12px; flex-wrap: wrap;">`;
    html += `<span style="font-size: 0.85rem; color: var(--text-secondary);">${App.t('exec.time')}: ${response.execution_time}</span>`;
    if (allPassed) {
      html += `<span class="badge badge-easy">${App.t('exec.allPassed')}</span>`;
    } else {
      html += `<span class="badge badge-hard">${response.total_tests - response.passed_tests} ${App.t('exec.failed')}</span>`;
    }
    html += `</div>`;

    // Test case results
    response.results.forEach((result, index) => {
      const statusClass = result.passed ? 'pass' : 'fail';
      const icon = result.passed ? '&#10003;' : '&#10007;';

      html += `<div class="test-result-item ${statusClass}" style="animation-delay: ${index * 0.05}s">`;
      html += `<span class="test-result-icon">${icon}</span>`;
      html += `<div class="test-result-content">`;
      html += `<div class="test-result-title">${App.t('exec.testCase')} #${result.test_case}</div>`;

      if (!result.passed) {
        html += `<div class="test-result-detail"><strong>Input:</strong> ${_escapeHtml(result.input)}</div>`;
        html += `<div class="test-result-detail"><strong>Expected:</strong> ${_escapeHtml(result.expected)}</div>`;
        html += `<div class="test-result-detail"><strong>Actual:</strong> <span class="text-danger">${_escapeHtml(result.actual)}</span></div>`;
      } else {
        html += `<div class="test-result-detail">${_escapeHtml(result.input)}</div>`;
      }

      html += `</div>`;
      html += `<span class="test-result-time">${result.execution_time}</span>`;
      html += `</div>`;
    });

    panel.innerHTML = html;

    // Expand and scroll
    const resultsPanel = document.getElementById('testResultsPanel');
    if (resultsPanel) {
      resultsPanel.classList.remove('hidden');
    }
    setTimeout(() => {
      resultsPanel && resultsPanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
  }

  function _displayError(message) {
    const panel = document.getElementById('testResultsBody');
    if (!panel) return;

    panel.innerHTML = `
      <div class="test-result-item error">
        <span class="test-result-icon">&#9888;</span>
        <div class="test-result-content">
          <div class="test-result-title text-danger">${App.t('exec.error')}</div>
          <div class="test-result-detail">${_escapeHtml(message)}</div>
        </div>
      </div>
    `;

    const resultsPanel = document.getElementById('testResultsPanel');
    if (resultsPanel) {
      resultsPanel.classList.remove('hidden');
    }
  }

  function _escapeHtml(str) {
    if (!str) return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
  }

  function setChallenge(challenge) {
    _currentChallenge = challenge;
    _lastError = null;
  }

  function getLastError() {
    return _lastError;
  }

  function isRunning() {
    return _isRunning;
  }

  function toggleResults() {
    const body = document.getElementById('testResultsBody');
    const toggle = document.getElementById('testResultsToggle');
    if (!body || !toggle) return;

    if (toggle.classList.contains('collapsed')) {
      toggle.classList.remove('collapsed');
      body.style.maxHeight = 'none';
      body.style.overflow = 'visible';
    } else {
      toggle.classList.add('collapsed');
      body.style.maxHeight = '0';
      body.style.overflow = 'hidden';
    }
  }

  return {
    runTests,
    submit,
    setChallenge,
    getLastError,
    isRunning,
    toggleResults,
  };
})();

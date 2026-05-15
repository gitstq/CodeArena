/* ============================================
   CodeArena - Challenge Listing & Detail Views
   ============================================ */

const ChallengeViews = (() => {
  let _currentFilters = {
    difficulty: 'All',
    category: 'All',
    search: '',
  };
  let _categories = [];
  let _challenges = [];

  // --- Challenge List View ---

  async function renderListView(container) {
    container.innerHTML = _renderListSkeleton();

    try {
      const [challengesData, categoriesData] = await Promise.all([
        API.getChallenges(_currentFilters),
        API.getCategories(),
      ]);

      _challenges = challengesData.challenges || challengesData;
      _categories = categoriesData.categories || categoriesData || [];

      container.innerHTML = `
        <div class="challenge-list-header animate-fade-in">
          <h1 data-i18n="challenges.title">Challenges</h1>
          <div class="challenge-filters">
            <div class="search-bar">
              <span class="search-bar-icon">&#128269;</span>
              <input type="text" class="input" id="challengeSearch" placeholder="${App.t('challenges.search')}" value="${_escapeHtml(_currentFilters.search)}">
            </div>
            <div class="filter-group" id="difficultyFilter">
              <button class="filter-btn ${_currentFilters.difficulty === 'All' ? 'active' : ''}" data-value="All">${App.t('filter.all')}</button>
              <button class="filter-btn ${_currentFilters.difficulty === 'Easy' ? 'active' : ''}" data-value="Easy">${App.t('filter.easy')}</button>
              <button class="filter-btn ${_currentFilters.difficulty === 'Medium' ? 'active' : ''}" data-value="Medium">${App.t('filter.medium')}</button>
              <button class="filter-btn ${_currentFilters.difficulty === 'Hard' ? 'active' : ''}" data-value="Hard">${App.t('filter.hard')}</button>
            </div>
            <select class="select" id="categoryFilter">
              <option value="All" ${_currentFilters.category === 'All' ? 'selected' : ''}>${App.t('filter.allCategories')}</option>
              ${_categories.map(cat => `<option value="${cat}" ${_currentFilters.category === cat ? 'selected' : ''}>${cat}</option>`).join('')}
            </select>
          </div>
        </div>
        <div class="challenge-grid" id="challengeGrid">
          ${_challenges.length > 0 ? _challenges.map(c => _renderChallengeCard(c)).join('') : _renderEmptyState()}
        </div>
      `;

      _bindListEvents(container);
    } catch (err) {
      container.innerHTML = `
        <div class="empty-state">
          <div class="empty-state-icon">&#9888;</div>
          <h3>${App.t('errors.loadFailed')}</h3>
          <p>${err.message}</p>
          <button class="btn btn-primary mt-2" onclick="ChallengeViews.renderListView(document.getElementById('mainContent'))">${App.t('common.retry')}</button>
        </div>
      `;
    }
  }

  function _renderChallengeCard(challenge) {
    const difficultyClass = challenge.difficulty.toLowerCase();
    const completedIcon = challenge.completed ? '<span class="challenge-card-completed" title="Completed">&#10003;</span>' : '';

    return `
      <div class="challenge-card animate-slide-up" data-challenge-id="${challenge.id}" role="button" tabindex="0" aria-label="${challenge.title}">
        <div class="challenge-card-header">
          <span class="challenge-card-title">${_escapeHtml(challenge.title)}</span>
          ${completedIcon}
        </div>
        <p class="challenge-card-desc">${_escapeHtml(challenge.description.split('\n')[0])}</p>
        <div class="challenge-card-meta">
          <span class="badge badge-${difficultyClass}">${challenge.difficulty}</span>
          <span class="badge badge-category">${challenge.category}</span>
          <span class="text-muted" style="font-size: 0.75rem;">${challenge.acceptance || ''}</span>
        </div>
      </div>
    `;
  }

  function _renderEmptyState() {
    return `
      <div class="empty-state" style="grid-column: 1 / -1;">
        <div class="empty-state-icon">&#128270;</div>
        <h3 data-i18n="challenges.noResults">${App.t('challenges.noResults')}</h3>
        <p data-i18n="challenges.tryDifferent">${App.t('challenges.tryDifferent')}</p>
      </div>
    `;
  }

  function _renderListSkeleton() {
    return `
      <div class="challenge-list-header">
        <div class="skeleton skeleton-title"></div>
        <div class="challenge-filters">
          <div class="skeleton" style="width: 200px; height: 38px;"></div>
          <div class="skeleton" style="width: 280px; height: 38px;"></div>
          <div class="skeleton" style="width: 140px; height: 38px;"></div>
        </div>
      </div>
      <div class="challenge-grid">
        ${Array(6).fill('<div class="skeleton skeleton-card"></div>').join('')}
      </div>
    `;
  }

  function _bindListEvents(container) {
    // Search input
    const searchInput = document.getElementById('challengeSearch');
    if (searchInput) {
      let searchTimeout;
      searchInput.addEventListener('input', (e) => {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(() => {
          _currentFilters.search = e.target.value;
          _debouncedRefresh(container);
        }, 300);
      });
    }

    // Difficulty filter
    const diffFilter = document.getElementById('difficultyFilter');
    if (diffFilter) {
      diffFilter.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          diffFilter.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          _currentFilters.difficulty = btn.dataset.value;
          _debouncedRefresh(container);
        });
      });
    }

    // Category filter
    const catFilter = document.getElementById('categoryFilter');
    if (catFilter) {
      catFilter.addEventListener('change', (e) => {
        _currentFilters.category = e.target.value;
        _debouncedRefresh(container);
      });
    }

    // Challenge card clicks
    const grid = document.getElementById('challengeGrid');
    if (grid) {
      grid.addEventListener('click', (e) => {
        const card = e.target.closest('.challenge-card');
        if (card) {
          const id = card.dataset.challengeId;
          window.location.hash = `#/challenge/${id}`;
        }
      });

      grid.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          const card = e.target.closest('.challenge-card');
          if (card) {
            const id = card.dataset.challengeId;
            window.location.hash = `#/challenge/${id}`;
          }
        }
      });
    }
  }

  let _refreshTimeout;
  function _debouncedRefresh(container) {
    clearTimeout(_refreshTimeout);
    _refreshTimeout = setTimeout(() => {
      renderListView(container);
    }, 200);
  }

  // --- Challenge Detail View ---

  async function renderDetailView(container, challengeId) {
    container.innerHTML = _renderDetailSkeleton();

    try {
      const challenge = await API.getChallenge(challengeId);
      _renderChallengeDetail(container, challenge);
    } catch (err) {
      container.innerHTML = `
        <div class="empty-state">
          <div class="empty-state-icon">&#9888;</div>
          <h3>${App.t('errors.loadFailed')}</h3>
          <p>${err.message}</p>
          <button class="btn btn-primary mt-2" onclick="window.location.hash='#/challenges'">${App.t('common.back')}</button>
        </div>
      `;
    }
  }

  function _renderChallengeDetail(container, challenge) {
    container.innerHTML = `
      <div class="challenge-detail">
        <div class="challenge-detail-toolbar animate-fade-in">
          <div style="display: flex; align-items: center; gap: 12px;">
            <a href="#/challenges" class="btn btn-ghost btn-sm" data-tooltip="${App.t('common.back')}">&#8592; ${App.t('common.back')}</a>
            <span class="challenge-detail-title">${_escapeHtml(challenge.title)}</span>
          </div>
          <div class="challenge-detail-actions">
            <span class="badge badge-${challenge.difficulty.toLowerCase()}">${challenge.difficulty}</span>
            <span class="badge badge-category">${challenge.category}</span>
            <span class="text-muted" style="font-size: 0.8rem;">${App.t('challenges.acceptance')}: ${challenge.acceptance || 'N/A'}</span>
          </div>
        </div>
        <div class="challenge-detail-body">
          <div class="problem-panel" id="problemPanel">
            <h2>${_escapeHtml(challenge.title)}</h2>
            <div class="problem-meta">
              <span class="badge badge-${challenge.difficulty.toLowerCase()}">${challenge.difficulty}</span>
              <span class="badge badge-category">${challenge.category}</span>
              ${challenge.completed ? '<span class="badge badge-easy">&#10003; Completed</span>' : ''}
            </div>
            <div class="problem-description">
              ${_formatDescription(challenge)}
            </div>
          </div>
          <div class="editor-panel">
            <div class="editor-tabs" id="editorTabs">
              <button class="editor-tab active" data-lang="python">Python</button>
              <button class="editor-tab" data-lang="javascript">JavaScript</button>
              <button class="editor-tab" data-lang="go">Go</button>
              <button class="editor-tab" data-lang="rust">Rust</button>
            </div>
            <div class="editor-container" id="editorContainer"></div>
            <div class="editor-actions">
              <div class="editor-actions-left">
                <button class="btn btn-primary" id="runCodeBtn">
                  <span data-i18n="exec.run">Run Tests</span> <span class="kbd">Ctrl+Enter</span>
                </button>
                <button class="btn btn-success" id="submitCodeBtn">
                  <span data-i18n="exec.submit">Submit</span> <span class="kbd">Ctrl+Shift+Enter</span>
                </button>
              </div>
              <div class="editor-actions-right">
                <button class="btn btn-outline btn-sm" id="hintBtn" data-tooltip="${App.t('challenges.getHint')}">
                  &#128161; <span data-i18n="challenges.hint">Hint</span>
                </button>
                <button class="btn btn-outline btn-sm" id="aiMentorBtn" data-tooltip="${App.t('ai.title')}">
                  &#129302; <span data-i18n="ai.title">AI Mentor</span>
                </button>
                <button class="btn btn-outline btn-sm" id="resetCodeBtn" data-tooltip="${App.t('challenges.reset')}">
                  &#128260; <span data-i18n="challenges.reset">Reset</span>
                </button>
              </div>
            </div>
            <div class="test-results-panel hidden" id="testResultsPanel">
              <div class="test-results-header" id="testResultsHeader">
                <h4 id="testResultsHeaderTitle">${App.t('exec.results')}</h4>
                <span class="test-results-toggle" id="testResultsToggle">&#9660;</span>
              </div>
              <div class="test-results-body" id="testResultsBody"></div>
            </div>
          </div>
        </div>
      </div>
    `;

    _bindDetailEvents(challenge);
  }

  function _formatDescription(challenge) {
    let html = '';

    // Main description
    html += `<p>${_escapeHtml(challenge.description).replace(/\n/g, '<br>')}</p>`;

    // Examples
    if (challenge.examples && challenge.examples.length > 0) {
      html += `<h3>${App.t('challenges.examples')}</h3>`;
      challenge.examples.forEach((ex, i) => {
        html += `<p><strong>${App.t('challenges.example')} ${i + 1}:</strong></p>`;
        html += `<pre>Input: ${_escapeHtml(ex.input)}\nOutput: ${_escapeHtml(ex.output)}`;
        if (ex.explanation) {
          html += `\nExplanation: ${_escapeHtml(ex.explanation)}`;
        }
        html += `</pre>`;
      });
    }

    // Constraints
    if (challenge.constraints && challenge.constraints.length > 0) {
      html += `<h3>${App.t('challenges.constraints')}</h3>`;
      html += `<ul>`;
      challenge.constraints.forEach(c => {
        html += `<li><code>${_escapeHtml(c)}</code></li>`;
      });
      html += `</ul>`;
    }

    // Test cases count
    if (challenge.test_cases) {
      html += `<p class="text-muted mt-2" style="font-size: 0.8rem;">${App.t('challenges.testCases')}: ${challenge.test_cases.length} ${App.t('challenges.hiddenCases')}</p>`;
    }

    return html;
  }

  function _renderDetailSkeleton() {
    return `
      <div class="challenge-detail">
        <div class="challenge-detail-toolbar">
          <div class="skeleton" style="width: 200px; height: 24px;"></div>
          <div style="display: flex; gap: 8px;">
            <div class="skeleton" style="width: 60px; height: 24px;"></div>
            <div class="skeleton" style="width: 80px; height: 24px;"></div>
          </div>
        </div>
        <div class="challenge-detail-body">
          <div class="problem-panel">
            <div class="skeleton skeleton-title"></div>
            <div class="skeleton skeleton-text" style="width: 80%;"></div>
            <div class="skeleton skeleton-text" style="width: 60%;"></div>
            <div class="skeleton skeleton-text" style="width: 90%;"></div>
            <div class="skeleton skeleton-text" style="width: 40%;"></div>
          </div>
          <div class="editor-panel">
            <div class="loading-overlay" style="height: 100%;">
              <div class="spinner spinner-lg"></div>
              <span class="loading-text">Loading challenge...</span>
            </div>
          </div>
        </div>
      </div>
    `;
  }

  function _bindDetailEvents(challenge) {
    // Set challenge for execution
    ExecutionManager.setChallenge(challenge);
    EditorManager.setChallenge(challenge.id);

    // Initialize editor
    EditorManager.init('editorContainer').then(() => {
      EditorManager.focus();
    });

    // Language tabs
    const tabs = document.getElementById('editorTabs');
    if (tabs) {
      tabs.addEventListener('click', (e) => {
        const tab = e.target.closest('.editor-tab');
        if (!tab) return;
        tabs.querySelectorAll('.editor-tab').forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        EditorManager.setLanguage(tab.dataset.lang);
      });
    }

    // Run button
    const runBtn = document.getElementById('runCodeBtn');
    if (runBtn) {
      runBtn.addEventListener('click', () => ExecutionManager.runTests());
    }

    // Submit button
    const submitBtn = document.getElementById('submitCodeBtn');
    if (submitBtn) {
      submitBtn.addEventListener('click', () => ExecutionManager.submit());
    }

    // Hint button
    const hintBtn = document.getElementById('hintBtn');
    if (hintBtn) {
      hintBtn.addEventListener('click', () => {
        if (typeof AIMentor !== 'undefined') {
          AIMentor.showHints(challenge.id);
        }
      });
    }

    // AI Mentor button
    const aiBtn = document.getElementById('aiMentorBtn');
    if (aiBtn) {
      aiBtn.addEventListener('click', () => {
        if (typeof AIMentor !== 'undefined') {
          AIMentor.open();
        }
      });
    }

    // Reset button
    const resetBtn = document.getElementById('resetCodeBtn');
    if (resetBtn) {
      resetBtn.addEventListener('click', () => {
        if (confirm(App.t('challenges.confirmReset'))) {
          const lang = EditorManager.getLanguage();
          EditorManager.setLanguage(lang);
          // Clear saved code
          try {
            localStorage.removeItem(`codearena_code_${challenge.id}_${lang}`);
          } catch (e) {}
          App.showToast(App.t('challenges.codeReset'), 'info');
        }
      });
    }

    // Test results toggle
    const resultsHeader = document.getElementById('testResultsHeader');
    if (resultsHeader) {
      resultsHeader.addEventListener('click', () => ExecutionManager.toggleResults());
    }
  }

  function _escapeHtml(str) {
    if (!str) return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
  }

  return {
    renderListView,
    renderDetailView,
  };
})();

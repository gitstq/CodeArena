/* ============================================
   CodeArena - Main Application Logic & Routing
   ============================================ */

const App = (() => {
  // --- State ---
  let _currentView = 'challenges';
  let _currentLang = 'en';
  let _settings = {
    fontSize: 14,
    minimap: true,
    wordWrap: 'on',
    tabSize: 4,
    autoSave: true,
    vimMode: false,
  };

  // --- i18n Translations ---
  const _translations = {
    en: {
      'nav.challenges': 'Challenges',
      'nav.progress': 'Progress',
      'nav.settings': 'Settings',
      'challenges.title': 'Challenges',
      'challenges.search': 'Search challenges...',
      'challenges.noResults': 'No challenges found',
      'challenges.tryDifferent': 'Try adjusting your filters or search terms',
      'challenges.examples': 'Examples',
      'challenges.example': 'Example',
      'challenges.constraints': 'Constraints',
      'challenges.testCases': 'Test cases',
      'challenges.hiddenCases': '(includes hidden test cases)',
      'challenges.acceptance': 'Acceptance',
      'challenges.hint': 'Hint',
      'challenges.getHint': 'Get a hint',
      'challenges.reset': 'Reset Code',
      'challenges.confirmReset': 'Are you sure you want to reset your code?',
      'challenges.codeReset': 'Code has been reset',
      'filter.all': 'All',
      'filter.easy': 'Easy',
      'filter.medium': 'Medium',
      'filter.hard': 'Hard',
      'filter.allCategories': 'All Categories',
      'exec.run': 'Run Tests',
      'exec.submit': 'Submit',
      'exec.running': 'Running...',
      'exec.submitting': 'Submitting...',
      'exec.results': 'Test Results',
      'exec.testCase': 'Test Case',
      'exec.time': 'Time',
      'exec.allPassed': 'All Passed',
      'exec.failed': 'Failed',
      'exec.error': 'Runtime Error',
      'exec.executing': 'Executing code...',
      'exec.accepted': 'Accepted',
      'exec.wrong': 'Wrong Answer',
      'progress.title': 'Progress',
      'progress.subtitle': 'Track your coding journey',
      'progress.completed': 'Completed',
      'progress.streak': 'Day Streak',
      'progress.accuracy': 'Accuracy',
      'progress.overallProgress': 'Overall Progress',
      'progress.difficultyDist': 'Difficulty Distribution',
      'progress.languageUsage': 'Language Usage',
      'progress.activity': 'Daily Activity',
      'progress.achievements': 'Achievements',
      'progress.recentSubmissions': 'Recent Submissions',
      'ai.title': 'AI Mentor',
      'ai.placeholder': 'Ask AI for help with your code',
      'ai.actions': 'Use the buttons below to get AI assistance',
      'ai.review': 'Review Code',
      'ai.hint': 'Get Hint',
      'ai.explain': 'Explain Error',
      'ai.thinking': 'AI is thinking...',
      'ai.noCode': 'Please write some code first',
      'ai.noChallenge': 'No challenge selected',
      'ai.noError': 'No error to explain. Run your code first.',
      'ai.error': 'AI request failed',
      'ai.errorTitle': 'Something went wrong',
      'ai.hintLabel': 'Hint',
      'ai.nextHint': 'Show Next Hint',
      'ai.noMoreHints': 'No more hints available',
      'settings.title': 'Settings',
      'settings.editor': 'Editor Settings',
      'settings.fontSize': 'Font Size',
      'settings.fontSizeDesc': 'Adjust the editor font size',
      'settings.minimap': 'Minimap',
      'settings.minimapDesc': 'Show minimap on the right side',
      'settings.wordWrap': 'Word Wrap',
      'settings.wordWrapDesc': 'Wrap long lines',
      'settings.tabSize': 'Tab Size',
      'settings.tabSizeDesc': 'Number of spaces per tab',
      'settings.autoSave': 'Auto Save',
      'settings.autoSaveDesc': 'Automatically save code changes',
      'settings.language': 'Language',
      'settings.languageDesc': 'Interface language preference',
      'settings.about': 'About',
      'settings.version': 'Version',
      'common.back': 'Back',
      'common.retry': 'Retry',
      'common.save': 'Save',
      'common.cancel': 'Cancel',
      'errors.loadFailed': 'Failed to load data',
      'toast.saved': 'Settings saved successfully',
    },
    zh: {
      'nav.challenges': '挑战',
      'nav.progress': '进度',
      'nav.settings': '设置',
      'challenges.title': '编程挑战',
      'challenges.search': '搜索挑战...',
      'challenges.noResults': '未找到挑战',
      'challenges.tryDifferent': '尝试调整筛选条件或搜索词',
      'challenges.examples': '示例',
      'challenges.example': '示例',
      'challenges.constraints': '约束条件',
      'challenges.testCases': '测试用例',
      'challenges.hiddenCases': '（包含隐藏测试用例）',
      'challenges.acceptance': '通过率',
      'challenges.hint': '提示',
      'challenges.getHint': '获取提示',
      'challenges.reset': '重置代码',
      'challenges.confirmReset': '确定要重置代码吗？',
      'challenges.codeReset': '代码已重置',
      'filter.all': '全部',
      'filter.easy': '简单',
      'filter.medium': '中等',
      'filter.hard': '困难',
      'filter.allCategories': '全部分类',
      'exec.run': '运行测试',
      'exec.submit': '提交',
      'exec.running': '运行中...',
      'exec.submitting': '提交中...',
      'exec.results': '测试结果',
      'exec.testCase': '测试用例',
      'exec.time': '耗时',
      'exec.allPassed': '全部通过',
      'exec.failed': '失败',
      'exec.error': '运行错误',
      'exec.executing': '正在执行代码...',
      'exec.accepted': '已通过',
      'exec.wrong': '答案错误',
      'progress.title': '学习进度',
      'progress.subtitle': '追踪你的编程之旅',
      'progress.completed': '已完成',
      'progress.streak': '连续天数',
      'progress.accuracy': '正确率',
      'progress.overallProgress': '总体进度',
      'progress.difficultyDist': '难度分布',
      'progress.languageUsage': '语言使用',
      'progress.activity': '每日活动',
      'progress.achievements': '成就',
      'progress.recentSubmissions': '最近提交',
      'ai.title': 'AI 导师',
      'ai.placeholder': '向 AI 寻求代码帮助',
      'ai.actions': '使用下方按钮获取 AI 辅助',
      'ai.review': '代码审查',
      'ai.hint': '获取提示',
      'ai.explain': '解释错误',
      'ai.thinking': 'AI 正在思考...',
      'ai.noCode': '请先编写代码',
      'ai.noChallenge': '未选择挑战',
      'ai.noError': '没有需要解释的错误，请先运行代码',
      'ai.error': 'AI 请求失败',
      'ai.errorTitle': '出错了',
      'ai.hintLabel': '提示',
      'ai.nextHint': '显示下一个提示',
      'ai.noMoreHints': '没有更多提示了',
      'settings.title': '设置',
      'settings.editor': '编辑器设置',
      'settings.fontSize': '字体大小',
      'settings.fontSizeDesc': '调整编辑器字体大小',
      'settings.minimap': '小地图',
      'settings.minimapDesc': '在右侧显示代码小地图',
      'settings.wordWrap': '自动换行',
      'settings.wordWrapDesc': '对长行进行自动换行',
      'settings.tabSize': '缩进大小',
      'settings.tabSizeDesc': '每个 Tab 对应的空格数',
      'settings.autoSave': '自动保存',
      'settings.autoSaveDesc': '自动保存代码更改',
      'settings.language': '语言',
      'settings.languageDesc': '界面语言偏好',
      'settings.about': '关于',
      'settings.version': '版本',
      'common.back': '返回',
      'common.retry': '重试',
      'common.save': '保存',
      'common.cancel': '取消',
      'errors.loadFailed': '加载数据失败',
      'toast.saved': '设置已保存',
    },
    'zh-tw': {
      'nav.challenges': '挑戰',
      'nav.progress': '進度',
      'nav.settings': '設定',
      'challenges.title': '程式挑戰',
      'challenges.search': '搜尋挑戰...',
      'challenges.noResults': '未找到挑戰',
      'challenges.tryDifferent': '嘗試調整篩選條件或搜尋詞',
      'challenges.examples': '範例',
      'challenges.example': '範例',
      'challenges.constraints': '約束條件',
      'challenges.testCases': '測試用例',
      'challenges.hiddenCases': '（包含隱藏測試用例）',
      'challenges.acceptance': '通過率',
      'challenges.hint': '提示',
      'challenges.getHint': '取得提示',
      'challenges.reset': '重設程式碼',
      'challenges.confirmReset': '確定要重設程式碼嗎？',
      'challenges.codeReset': '程式碼已重設',
      'filter.all': '全部',
      'filter.easy': '簡單',
      'filter.medium': '中等',
      'filter.hard': '困難',
      'filter.allCategories': '全部分類',
      'exec.run': '執行測試',
      'exec.submit': '提交',
      'exec.running': '執行中...',
      'exec.submitting': '提交中...',
      'exec.results': '測試結果',
      'exec.testCase': '測試用例',
      'exec.time': '耗時',
      'exec.allPassed': '全部通過',
      'exec.failed': '失敗',
      'exec.error': '執行錯誤',
      'exec.executing': '正在執行程式碼...',
      'exec.accepted': '已通過',
      'exec.wrong': '答案錯誤',
      'progress.title': '學習進度',
      'progress.subtitle': '追蹤你的程式之旅',
      'progress.completed': '已完成',
      'progress.streak': '連續天數',
      'progress.accuracy': '正確率',
      'progress.overallProgress': '總體進度',
      'progress.difficultyDist': '難度分佈',
      'progress.languageUsage': '語言使用',
      'progress.activity': '每日活動',
      'progress.achievements': '成就',
      'progress.recentSubmissions': '最近提交',
      'ai.title': 'AI 導師',
      'ai.placeholder': '向 AI 尋求程式碼幫助',
      'ai.actions': '使用下方按鈕取得 AI 輔助',
      'ai.review': '程式碼審查',
      'ai.hint': '取得提示',
      'ai.explain': '解釋錯誤',
      'ai.thinking': 'AI 正在思考...',
      'ai.noCode': '請先撰寫程式碼',
      'ai.noChallenge': '未選擇挑戰',
      'ai.noError': '沒有需要解釋的錯誤，請先執行程式碼',
      'ai.error': 'AI 請求失敗',
      'ai.errorTitle': '出錯了',
      'ai.hintLabel': '提示',
      'ai.nextHint': '顯示下一個提示',
      'ai.noMoreHints': '沒有更多提示了',
      'settings.title': '設定',
      'settings.editor': '編輯器設定',
      'settings.fontSize': '字體大小',
      'settings.fontSizeDesc': '調整編輯器字體大小',
      'settings.minimap': '小地圖',
      'settings.minimapDesc': '在右側顯示程式碼小地圖',
      'settings.wordWrap': '自動換行',
      'settings.wordWrapDesc': '對長行進行自動換行',
      'settings.tabSize': '縮排大小',
      'settings.tabSizeDesc': '每個 Tab 對應的空格數',
      'settings.autoSave': '自動儲存',
      'settings.autoSaveDesc': '自動儲存程式碼變更',
      'settings.language': '語言',
      'settings.languageDesc': '介面語言偏好',
      'settings.about': '關於',
      'settings.version': '版本',
      'common.back': '返回',
      'common.retry': '重試',
      'common.save': '儲存',
      'common.cancel': '取消',
      'errors.loadFailed': '載入資料失敗',
      'toast.saved': '設定已儲存',
    },
  };

  // --- Translation Function ---
  function t(key) {
    return (_translations[_currentLang] && _translations[_currentLang][key]) || _translations.en[key] || key;
  }

  function setLanguage(lang) {
    if (!_translations[lang]) return;
    _currentLang = lang;
    try {
      localStorage.setItem('codearena_lang', lang);
    } catch (e) {}
    _updateUITranslations();
    _updateLangButtons();
  }

  function _updateUITranslations() {
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      const translation = t(key);
      if (translation) {
        el.textContent = translation;
      }
    });

    // Update placeholders
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
      const key = el.getAttribute('data-i18n-placeholder');
      const translation = t(key);
      if (translation) {
        el.placeholder = translation;
      }
    });
  }

  function _updateLangButtons() {
    document.querySelectorAll('.lang-btn').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.lang === _currentLang);
    });
  }

  // --- Toast Notifications ---
  function showToast(message, type = 'info', duration = 4000) {
    const container = document.getElementById('toastContainer');
    if (!container) return;

    const icons = {
      success: '&#10003;',
      error: '&#10007;',
      warning: '&#9888;',
      info: '&#8505;',
    };

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
      <span class="toast-icon">${icons[type] || icons.info}</span>
      <span class="toast-message">${message}</span>
      <button class="toast-close" onclick="this.parentElement.remove()">&times;</button>
    `;

    container.appendChild(toast);

    setTimeout(() => {
      toast.classList.add('removing');
      setTimeout(() => {
        if (toast.parentElement) toast.remove();
      }, 300);
    }, duration);
  }

  // --- Modal ---
  function showModal(title, bodyHtml, actions = []) {
    const overlay = document.getElementById('modalOverlay');
    const modalTitle = document.getElementById('modalTitle');
    const modalBody = document.getElementById('modalBody');
    const modalFooter = document.getElementById('modalFooter');

    if (!overlay) return;

    modalTitle.textContent = title;
    modalBody.innerHTML = bodyHtml;
    modalFooter.innerHTML = '';

    actions.forEach(action => {
      const btn = document.createElement('button');
      btn.className = `btn ${action.class || 'btn-outline'}`;
      btn.textContent = action.label;
      btn.addEventListener('click', () => {
        closeModal();
        if (action.onClick) action.onClick();
      });
      modalFooter.appendChild(btn);
    });

    overlay.classList.add('active');
  }

  function closeModal() {
    const overlay = document.getElementById('modalOverlay');
    if (overlay) overlay.classList.remove('active');
  }

  // --- SPA Router ---
  function _parseRoute() {
    const hash = window.location.hash.slice(1) || '/';
    const parts = hash.split('/').filter(Boolean);

    if (parts.length === 0 || parts[0] === '') {
      return { view: 'challenges', params: {} };
    }

    if (parts[0] === 'challenges' && parts.length === 1) {
      return { view: 'challenges', params: {} };
    }

    if (parts[0] === 'challenge' && parts.length >= 2) {
      return { view: 'challenge', params: { id: parts[1] } };
    }

    if (parts[0] === 'progress') {
      return { view: 'progress', params: {} };
    }

    if (parts[0] === 'settings') {
      return { view: 'settings', params: {} };
    }

    return { view: 'challenges', params: {} };
  }

  function _navigate() {
    const route = _parseRoute();
    const mainContent = document.getElementById('mainContent');
    if (!mainContent) return;

    // Close AI mentor if open and navigating away from challenge
    if (route.view !== 'challenge' && AIMentor.isOpen()) {
      AIMentor.close();
    }

    // Update active nav link
    document.querySelectorAll('.nav-link, .mobile-menu-link').forEach(link => {
      const view = link.dataset.view;
      link.classList.toggle('active', view === route.view || (route.view === 'challenge' && view === 'challenges'));
    });

    // Close mobile menu
    _closeMobileMenu();

    // Dispose editor when leaving challenge view
    if (_currentView === 'challenge' && route.view !== 'challenge') {
      EditorManager.dispose();
      AIMentor.resetHints();
    }

    _currentView = route.view;

    // Render view
    switch (route.view) {
      case 'challenges':
        ChallengeViews.renderListView(mainContent);
        break;
      case 'challenge':
        ChallengeViews.renderDetailView(mainContent, route.params.id);
        break;
      case 'progress':
        ProgressDashboard.render(mainContent);
        break;
      case 'settings':
        _renderSettings(mainContent);
        break;
      default:
        ChallengeViews.renderListView(mainContent);
    }

    // Scroll to top
    window.scrollTo(0, 0);
  }

  // --- Settings View ---
  function _renderSettings(container) {
    container.innerHTML = `
      <div class="settings-view animate-fade-in">
        <h1 data-i18n="settings.title">${t('settings.title')}</h1>

        <div class="settings-group">
          <h3 data-i18n="settings.editor">${t('settings.editor')}</h3>

          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.fontSize')}
              <small data-i18n="settings.fontSizeDesc">${t('settings.fontSizeDesc')}</small>
            </div>
            <div style="display: flex; align-items: center; gap: 10px;">
              <input type="range" class="range-slider" id="fontSizeSlider" min="10" max="24" value="${_settings.fontSize}">
              <span id="fontSizeValue" style="font-size: 0.85rem; min-width: 30px; text-align: center;">${_settings.fontSize}px</span>
            </div>
          </div>

          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.minimap')}
              <small data-i18n="settings.minimapDesc">${t('settings.minimapDesc')}</small>
            </div>
            <div class="toggle ${_settings.minimap ? 'active' : ''}" id="minimapToggle"></div>
          </div>

          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.wordWrap')}
              <small data-i18n="settings.wordWrapDesc">${t('settings.wordWrapDesc')}</small>
            </div>
            <div class="toggle ${_settings.wordWrap === 'on' ? 'active' : ''}" id="wordWrapToggle"></div>
          </div>

          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.tabSize')}
              <small data-i18n="settings.tabSizeDesc">${t('settings.tabSizeDesc')}</small>
            </div>
            <select class="select" id="tabSizeSelect">
              <option value="2" ${_settings.tabSize === 2 ? 'selected' : ''}>2</option>
              <option value="4" ${_settings.tabSize === 4 ? 'selected' : ''}>4</option>
              <option value="8" ${_settings.tabSize === 8 ? 'selected' : ''}>8</option>
            </select>
          </div>

          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.autoSave')}
              <small data-i18n="settings.autoSaveDesc">${t('settings.autoSaveDesc')}</small>
            </div>
            <div class="toggle ${_settings.autoSave ? 'active' : ''}" id="autoSaveToggle"></div>
          </div>
        </div>

        <div class="settings-group">
          <h3 data-i18n="settings.language">${t('settings.language')}</h3>
          <div class="setting-row">
            <div class="setting-label">
              ${t('settings.language')}
              <small data-i18n="settings.languageDesc">${t('settings.languageDesc')}</small>
            </div>
            <select class="select" id="languageSelect">
              <option value="en" ${_currentLang === 'en' ? 'selected' : ''}>English</option>
              <option value="zh" ${_currentLang === 'zh' ? 'selected' : ''}>简体中文</option>
              <option value="zh-tw" ${_currentLang === 'zh-tw' ? 'selected' : ''}>繁體中文</option>
            </select>
          </div>
        </div>

        <div class="settings-group">
          <h3 data-i18n="settings.about">${t('settings.about')}</h3>
          <div class="setting-row">
            <div class="setting-label">CodeArena</div>
            <span class="text-muted" style="font-size: 0.85rem;" data-i18n="settings.version">${t('settings.version')}: 1.0.0</span>
          </div>
          <div class="setting-row">
            <div class="setting-label">Monaco Editor</div>
            <span class="text-muted" style="font-size: 0.85rem;">v0.45.0</span>
          </div>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 16px;">
          <button class="btn btn-primary" id="saveSettingsBtn" data-i18n="common.save">${t('common.save')}</button>
          <button class="btn btn-danger" id="clearDataBtn">${t('settings.clearData') || 'Clear All Data'}</button>
        </div>
      </div>
    `;

    _bindSettingsEvents(container);
  }

  function _bindSettingsEvents(container) {
    // Font size slider
    const fontSizeSlider = document.getElementById('fontSizeSlider');
    const fontSizeValue = document.getElementById('fontSizeValue');
    if (fontSizeSlider && fontSizeValue) {
      fontSizeSlider.addEventListener('input', (e) => {
        fontSizeValue.textContent = e.target.value + 'px';
      });
    }

    // Toggle switches
    ['minimapToggle', 'wordWrapToggle', 'autoSaveToggle'].forEach(id => {
      const toggle = document.getElementById(id);
      if (toggle) {
        toggle.addEventListener('click', () => {
          toggle.classList.toggle('active');
        });
      }
    });

    // Save settings
    const saveBtn = document.getElementById('saveSettingsBtn');
    if (saveBtn) {
      saveBtn.addEventListener('click', () => {
        const fontSize = parseInt(document.getElementById('fontSizeSlider')?.value || 14);
        const minimap = document.getElementById('minimapToggle')?.classList.contains('active') ?? true;
        const wordWrap = document.getElementById('wordWrapToggle')?.classList.contains('active') ? 'on' : 'off';
        const tabSize = parseInt(document.getElementById('tabSizeSelect')?.value || 4);
        const autoSave = document.getElementById('autoSaveToggle')?.classList.contains('active') ?? true;
        const language = document.getElementById('languageSelect')?.value || 'en';

        _settings = { fontSize, minimap, wordWrap, tabSize, autoSave };

        // Save to localStorage
        try {
          localStorage.setItem('codearena_settings', JSON.stringify(_settings));
        } catch (e) {}

        // Apply editor settings
        EditorManager.updateSettings(_settings);

        // Apply language
        if (language !== _currentLang) {
          setLanguage(language);
        }

        showToast(t('toast.saved'), 'success');
      });
    }

    // Clear data
    const clearBtn = document.getElementById('clearDataBtn');
    if (clearBtn) {
      clearBtn.addEventListener('click', () => {
        showModal(
          'Clear All Data',
          '<p>This will delete all saved code, settings, and progress. This action cannot be undone.</p>',
          [
            { label: t('common.cancel'), class: 'btn-outline' },
            {
              label: 'Clear All',
              class: 'btn-danger',
              onClick: () => {
                try {
                  const keys = Object.keys(localStorage).filter(k => k.startsWith('codearena_'));
                  keys.forEach(k => localStorage.removeItem(k));
                } catch (e) {}
                showToast('All data cleared', 'success');
              },
            },
          ]
        );
      });
    }
  }

  // --- Mobile Menu ---
  function _toggleMobileMenu() {
    const hamburger = document.getElementById('navHamburger');
    const overlay = document.getElementById('mobileMenuOverlay');
    const menu = document.getElementById('mobileMenu');

    hamburger?.classList.toggle('active');
    overlay?.classList.toggle('active');
    menu?.classList.toggle('active');
  }

  function _closeMobileMenu() {
    const hamburger = document.getElementById('navHamburger');
    const overlay = document.getElementById('mobileMenuOverlay');
    const menu = document.getElementById('mobileMenu');

    hamburger?.classList.remove('active');
    overlay?.classList.remove('active');
    menu?.classList.remove('active');
  }

  // --- Navbar scroll effect ---
  function _handleScroll() {
    const navbar = document.getElementById('navbar');
    if (navbar) {
      navbar.classList.toggle('scrolled', window.scrollY > 10);
    }
  }

  // --- Load saved settings ---
  function _loadSettings() {
    try {
      const saved = localStorage.getItem('codearena_settings');
      if (saved) {
        Object.assign(_settings, JSON.parse(saved));
      }
    } catch (e) {}

    try {
      const savedLang = localStorage.getItem('codearena_lang');
      if (savedLang && _translations[savedLang]) {
        _currentLang = savedLang;
      }
    } catch (e) {}
  }

  // --- Global keyboard shortcuts ---
  function _setupKeyboardShortcuts() {
    document.addEventListener('keydown', (e) => {
      // Escape to close modals/panels
      if (e.key === 'Escape') {
        if (AIMentor.isOpen()) {
          AIMentor.close();
        } else {
          closeModal();
        }
      }
    });
  }

  // --- Initialization ---
  function init() {
    _loadSettings();

    // Apply saved settings to editor
    EditorManager.updateSettings(_settings);

    // Set language
    _updateLangButtons();
    _updateUITranslations();

    // Event listeners
    window.addEventListener('hashchange', _navigate);
    window.addEventListener('scroll', _handleScroll, { passive: true });

    // Hamburger menu
    document.getElementById('navHamburger')?.addEventListener('click', _toggleMobileMenu);
    document.getElementById('mobileMenuOverlay')?.addEventListener('click', _closeMobileMenu);

    // Language switcher
    document.querySelectorAll('.lang-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        setLanguage(btn.dataset.lang);
      });
    });

    // AI Mentor panel
    document.getElementById('aiMentorClose')?.addEventListener('click', () => AIMentor.close());
    document.getElementById('aiMentorOverlay')?.addEventListener('click', () => AIMentor.close());

    // AI Mentor action buttons
    document.getElementById('aiReviewBtn')?.addEventListener('click', () => AIMentor.reviewCode());
    document.getElementById('aiHintBtn')?.addEventListener('click', () => AIMentor.getHint());
    document.getElementById('aiExplainBtn')?.addEventListener('click', () => AIMentor.explainError());

    // Modal close
    document.getElementById('modalClose')?.addEventListener('click', closeModal);
    document.getElementById('modalOverlay')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) closeModal();
    });

    // Keyboard shortcuts
    _setupKeyboardShortcuts();

    // Initial route
    if (!window.location.hash || window.location.hash === '#') {
      window.location.hash = '#/challenges';
    } else {
      _navigate();
    }
  }

  // Start app when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // Public API
  return {
    t,
    setLanguage,
    showToast,
    showModal,
    closeModal,
    getSettings: () => ({ ..._settings }),
    getCurrentLang: () => _currentLang,
    getCurrentView: () => _currentView,
  };
})();

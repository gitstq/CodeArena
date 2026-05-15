/* ============================================
   CodeArena - Code Editor Management (Monaco)
   ============================================ */

const EditorManager = (() => {
  let _editor = null;
  let _monacoLoaded = false;
  let _loading = false;
  let _currentLanguage = 'python';
  let _currentChallengeId = null;
  let _editorSettings = {
    fontSize: 14,
    minimap: true,
    wordWrap: 'on',
    tabSize: 4,
    theme: 'vs-dark',
    automaticLayout: true,
  };

  const _languageMap = {
    python: 'python',
    javascript: 'javascript',
    go: 'go',
    rust: 'rust',
  };

  const _defaultTemplates = {
    python: `def solution(data):
    """
    Write your solution here.
    """
    # Your code starts here
    result = None
    return result
`,
    javascript: `/**
 * Write your solution here.
 * @param {*} data - Input data
 * @return {*} - Result
 */
function solution(data) {
  // Your code starts here
  let result = null;
  return result;
}
`,
    go: `package main

// Solution writes your solution to stdout
func Solution(data interface{}) interface{} {
\t// Your code starts here
\tresult := nil
\treturn result
}
`,
    rust: `/// Write your solution here.
/// # Arguments
/// * \`data\` - Input data
pub fn solution(data: &dyn std::any::Any) -> Option<Box<dyn std::any::Any>> {
    // Your code starts here
    None
}
`,
  };

  function _loadMonacoScript() {
    return new Promise((resolve, reject) => {
      if (window.monaco) {
        resolve();
        return;
      }

      // Configure Monaco loader
      window.require = { config: { paths: { vs: 'https://cdn.jsdelivr.net/npm/monaco-editor@0.45.0/min/vs' } } };

      const script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/npm/monaco-editor@0.45.0/min/vs/loader.js';
      script.async = true;
      script.onload = () => {
        window.require(['vs/editor/editor.main'], () => {
          _monacoLoaded = true;
          resolve();
        }, reject);
      };
      script.onerror = () => reject(new Error('Failed to load Monaco Editor'));
      document.head.appendChild(script);
    });
  }

  async function init(containerId) {
    if (_editor) {
      _editor.dispose();
      _editor = null;
    }

    const container = document.getElementById(containerId);
    if (!container) {
      console.error('Editor container not found:', containerId);
      return;
    }

    if (!_monacoLoaded) {
      _loading = true;
      container.innerHTML = '<div class="loading-overlay"><div class="spinner spinner-lg"></div><span class="loading-text">Loading editor...</span></div>';

      try {
        await _loadMonacoScript();
      } catch (err) {
        container.innerHTML = '<div class="loading-overlay"><p style="color: var(--accent-red);">Failed to load editor. Check your network connection.</p></div>';
        _loading = false;
        return;
      }
      _loading = false;
    }

    container.innerHTML = '';

    _editor = window.monaco.editor.create(container, {
      value: _defaultTemplates[_currentLanguage] || _defaultTemplates.python,
      language: _languageMap[_currentLanguage] || 'python',
      theme: _editorSettings.theme,
      fontSize: _editorSettings.fontSize,
      minimap: { enabled: _editorSettings.minimap },
      wordWrap: _editorSettings.wordWrap,
      tabSize: _editorSettings.tabSize,
      automaticLayout: _editorSettings.automaticLayout,
      scrollBeyondLastLine: false,
      renderLineHighlight: 'all',
      selectOnLineNumbers: true,
      roundedSelection: false,
      cursorBlinking: 'smooth',
      cursorSmoothCaretAnimation: 'on',
      smoothScrolling: true,
      contextmenu: true,
      folding: true,
      foldingStrategy: 'indentation',
      showFoldingControls: 'mouseover',
      bracketPairColorization: { enabled: true },
      guides: {
        indentation: true,
        bracketPairs: true,
      },
      padding: { top: 12 },
      lineNumbers: 'on',
      glyphMargin: true,
      renderWhitespace: 'selection',
      fontFamily: "'Cascadia Code', 'Fira Code', 'JetBrains Mono', 'Consolas', monospace",
      fontLigatures: true,
      suggest: {
        showKeywords: true,
        showSnippets: true,
      },
      scrollbar: {
        verticalScrollbarSize: 8,
        horizontalScrollbarSize: 8,
      },
    });

    // Add keyboard shortcut: Ctrl+Enter to run code
    _editor.addAction({
      id: 'run-code',
      label: 'Run Code',
      keybindings: [window.monaco.KeyMod.CtrlCmd | window.monaco.KeyCode.Enter],
      run: () => {
        if (typeof ExecutionManager !== 'undefined' && ExecutionManager.runTests) {
          ExecutionManager.runTests();
        }
      },
    });

    // Add Ctrl+Shift+Enter to submit
    _editor.addAction({
      id: 'submit-code',
      label: 'Submit Code',
      keybindings: [window.monaco.KeyMod.CtrlCmd | window.monaco.KeyMod.Shift | window.monaco.KeyCode.Enter],
      run: () => {
        if (typeof ExecutionManager !== 'undefined' && ExecutionManager.submit) {
          ExecutionManager.submit();
        }
      },
    });

    // Store saved code per challenge/language
    _restoreCode();
  }

  function setLanguage(language) {
    if (!_editor) return;

    // Save current code before switching
    _saveCode();

    _currentLanguage = language;
    const monacoLang = _languageMap[language] || 'python';
    window.monaco.editor.setModelLanguage(_editor.getModel(), monacoLang);

    // Check if there's saved code for this challenge/language combo
    const savedCode = _getSavedCode();
    if (savedCode) {
      _editor.setValue(savedCode);
    } else {
      _editor.setValue(_defaultTemplates[language] || _defaultTemplates.python);
    }
  }

  function getCode() {
    if (!_editor) return '';
    return _editor.getValue();
  }

  function setCode(code) {
    if (!_editor) return;
    _editor.setValue(code);
  }

  function setValue(code) {
    if (!_editor) return;
    const model = _editor.getModel();
    _editor.pushUndoStop();
    model.setValue(code);
    _editor.pushUndoStop();
  }

  function setChallenge(challengeId) {
    _currentChallengeId = challengeId;
    if (_editor) {
      _restoreCode();
    }
  }

  function getLanguage() {
    return _currentLanguage;
  }

  function focus() {
    if (_editor) _editor.focus();
  }

  function layout() {
    if (_editor) _editor.layout();
  }

  function updateSettings(settings) {
    Object.assign(_editorSettings, settings);
    if (!_editor) return;

    if (settings.fontSize !== undefined) _editor.updateOptions({ fontSize: settings.fontSize });
    if (settings.minimap !== undefined) _editor.updateOptions({ minimap: { enabled: settings.minimap } });
    if (settings.wordWrap !== undefined) _editor.updateOptions({ wordWrap: settings.wordWrap });
    if (settings.tabSize !== undefined) _editor.updateOptions({ tabSize: settings.tabSize });
    if (settings.theme !== undefined) _editor.updateOptions({ theme: settings.theme });
  }

  function getSettings() {
    return { ..._editorSettings };
  }

  function _saveCode() {
    if (!_editor || !_currentChallengeId) return;
    const code = _editor.getValue();
    const key = `codearena_code_${_currentChallengeId}_${_currentLanguage}`;
    try {
      localStorage.setItem(key, code);
    } catch (e) {
      // Storage full or unavailable
    }
  }

  function _getSavedCode() {
    if (!_currentChallengeId) return null;
    const key = `codearena_code_${_currentChallengeId}_${_currentLanguage}`;
    try {
      return localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function _restoreCode() {
    const savedCode = _getSavedCode();
    if (savedCode && _editor) {
      _editor.setValue(savedCode);
    }
  }

  function isReady() {
    return _monacoLoaded && _editor !== null;
  }

  function isLoading() {
    return _loading;
  }

  // Auto-save on change (debounced)
  let _saveTimeout = null;
  function _setupAutoSave() {
    if (!_editor) return;
    _editor.onDidChangeModelContent(() => {
      clearTimeout(_saveTimeout);
      _saveTimeout = setTimeout(() => {
        _saveCode();
      }, 2000);
    });
  }

  // Override init to add auto-save
  const _originalInit = init;
  // We handle auto-save inside init after editor creation

  function dispose() {
    if (_editor) {
      _saveCode();
      _editor.dispose();
      _editor = null;
    }
  }

  return {
    init,
    setLanguage,
    getCode,
    setCode,
    setValue,
    setChallenge,
    getLanguage,
    focus,
    layout,
    updateSettings,
    getSettings,
    isReady,
    isLoading,
    dispose,
  };
})();

/* ============================================
   CodeArena - Progress Tracking & Achievements
   ============================================ */

const ProgressDashboard = (() => {
  let _progressData = null;
  let _achievementsData = null;
  let _statsData = null;

  async function render(container) {
    container.innerHTML = _renderSkeleton();

    try {
      const [progress, achievements, stats] = await Promise.all([
        API.getProgress(),
        API.getAchievements(),
        API.getStats(),
      ]);

      _progressData = progress;
      _achievementsData = achievements.achievements || achievements;
      _statsData = stats;

      _renderDashboard(container);
    } catch (err) {
      container.innerHTML = `
        <div class="empty-state">
          <div class="empty-state-icon">&#9888;</div>
          <h3>${App.t('errors.loadFailed')}</h3>
          <p>${err.message}</p>
          <button class="btn btn-primary mt-2" onclick="ProgressDashboard.render(document.getElementById('mainContent'))">${App.t('common.retry')}</button>
        </div>
      `;
    }
  }

  function _renderDashboard(container) {
    const p = _progressData;
    const totalPercent = p.total_challenges > 0 ? Math.round((p.total_completed / p.total_challenges) * 100) : 0;

    container.innerHTML = `
      <div class="progress-dashboard animate-fade-in">
        <div class="progress-header">
          <h1 data-i18n="progress.title">${App.t('progress.title')}</h1>
          <p data-i18n="progress.subtitle">${App.t('progress.subtitle')}</p>
        </div>

        <!-- Stats Cards -->
        <div class="stats-grid">
          <div class="stat-card animate-slide-up" style="animation-delay: 0.05s">
            <div class="stat-value blue">${p.total_completed}</div>
            <div class="stat-label">${App.t('progress.completed')}</div>
          </div>
          <div class="stat-card animate-slide-up" style="animation-delay: 0.1s">
            <div class="stat-value green">${p.streak}</div>
            <div class="stat-label">${App.t('progress.streak')}</div>
          </div>
          <div class="stat-card animate-slide-up" style="animation-delay: 0.15s">
            <div class="stat-value yellow">${p.accuracy}%</div>
            <div class="stat-label">${App.t('progress.accuracy')}</div>
          </div>
          <div class="stat-card animate-slide-up" style="animation-delay: 0.2s">
            <div class="stat-value" style="color: var(--accent-purple);">${totalPercent}%</div>
            <div class="stat-label">${App.t('progress.overallProgress')}</div>
          </div>
        </div>

        <!-- Charts Row -->
        <div class="chart-section">
          <!-- Difficulty Distribution -->
          <div class="chart-card animate-slide-up" style="animation-delay: 0.25s">
            <h3>${App.t('progress.difficultyDist')}</h3>
            ${_renderDifficultyChart(p.difficulty_distribution)}
          </div>

          <!-- Language Usage -->
          <div class="chart-card animate-slide-up" style="animation-delay: 0.3s">
            <h3>${App.t('progress.languageUsage')}</h3>
            ${_renderLanguagePieChart(p.language_usage)}
          </div>
        </div>

        <!-- Activity Calendar -->
        <div class="chart-card mb-3 animate-slide-up" style="animation-delay: 0.35s">
          <h3>${App.t('progress.activity')}</h3>
          ${_renderActivityCalendar(p.daily_activity)}
        </div>

        <!-- Achievements -->
        <div class="chart-card mb-3 animate-slide-up" style="animation-delay: 0.4s">
          <h3>${App.t('progress.achievements')} (${_achievementsData.filter(a => a.unlocked).length}/${_achievementsData.length})</h3>
          <div class="achievements-grid">
            ${_achievementsData.map(a => _renderAchievementCard(a)).join('')}
          </div>
        </div>

        <!-- Recent Submissions -->
        <div class="chart-card animate-slide-up" style="animation-delay: 0.45s">
          <h3>${App.t('progress.recentSubmissions')}</h3>
          <div class="recent-list">
            ${p.recent_submissions.map(s => _renderRecentSubmission(s)).join('')}
          </div>
        </div>
      </div>
    `;
  }

  function _renderDifficultyChart(distribution) {
    const total = Object.values(distribution).reduce((a, b) => a + b, 0) || 1;
    const items = [
      { key: 'easy', label: App.t('filter.easy'), value: distribution.easy || 0, color: 'easy' },
      { key: 'medium', label: App.t('filter.medium'), value: distribution.medium || 0, color: 'medium' },
      { key: 'hard', label: App.t('filter.hard'), value: distribution.hard || 0, color: 'hard' },
    ];

    return `
      <div class="bar-chart">
        ${items.map(item => `
          <div class="bar-item">
            <span class="bar-label">${item.label}</span>
            <div class="bar-track">
              <div class="bar-fill ${item.color}" style="width: ${Math.max((item.value / total) * 100, item.value > 0 ? 8 : 0)}%">
                ${item.value > 0 ? `<span class="bar-value">${item.value}</span>` : ''}
              </div>
            </div>
          </div>
        `).join('')}
      </div>
    `;
  }

  function _renderLanguagePieChart(usage) {
    const total = Object.values(usage).reduce((a, b) => a + b, 0) || 1;
    const colors = {
      python: '#4fc3f7',
      javascript: '#ffd54f',
      go: '#66bb6a',
      rust: '#ef5350',
    };
    const labels = {
      python: 'Python',
      javascript: 'JavaScript',
      go: 'Go',
      rust: 'Rust',
    };

    // Build conic-gradient
    let gradientParts = [];
    let currentAngle = 0;
    const entries = Object.entries(usage).filter(([_, v]) => v > 0);

    entries.forEach(([lang, value], i) => {
      const startAngle = currentAngle;
      const endAngle = currentAngle + (value / total) * 360;
      gradientParts.push(`${colors[lang] || '#888'} ${startAngle}deg ${endAngle}deg`);
      currentAngle = endAngle;
    });

    const gradient = gradientParts.length > 0
      ? `conic-gradient(${gradientParts.join(', ')})`
      : 'conic-gradient(var(--border-color) 0deg 360deg)';

    return `
      <div class="pie-chart-container">
        <div class="pie-chart" style="background: ${gradient};">
          <div class="pie-chart-center">${total}%</div>
        </div>
        <div class="pie-legend">
          ${entries.map(([lang, value]) => `
            <div class="pie-legend-item">
              <span class="pie-legend-dot" style="background: ${colors[lang] || '#888'}"></span>
              <span>${labels[lang] || lang}</span>
              <span style="margin-left: auto; font-weight: 600; color: var(--text-primary);">${Math.round((value / total) * 100)}%</span>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  }

  function _renderActivityCalendar(activity) {
    const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

    // Pad the beginning to align with day of week
    const today = new Date();
    const startOffset = (today.getDay() + 6) % 7; // Monday = 0

    let cells = '';

    // Day labels
    cells += '<div class="heatmap-labels">';
    days.forEach(d => {
      cells += `<span class="heatmap-label">${d}</span>`;
    });
    cells += '</div>';

    // Activity cells - show last 28 days (4 weeks)
    const data = activity || [];
    const totalCells = 28;

    // Pad start
    for (let i = 0; i < startOffset && i < totalCells; i++) {
      cells += '<div class="heatmap-cell"></div>';
    }

    for (let i = 0; i < totalCells - startOffset; i++) {
      const value = data[i] || 0;
      let level = '';
      if (value >= 4) level = 'level-4';
      else if (value >= 3) level = 'level-3';
      else if (value >= 2) level = 'level-2';
      else if (value >= 1) level = 'level-1';

      const daysAgo = totalCells - startOffset - i;
      const date = new Date(today);
      date.setDate(date.getDate() - daysAgo);
      const dateStr = date.toLocaleDateString();

      cells += `<div class="heatmap-cell ${level}" title="${dateStr}: ${value} submissions"></div>`;
    }

    return `<div class="heatmap-grid">${cells}</div>`;
  }

  function _renderAchievementCard(achievement) {
    const statusClass = achievement.unlocked ? 'unlocked' : 'locked';
    return `
      <div class="achievement-card ${statusClass}" title="${achievement.description}">
        <span class="achievement-icon">${achievement.icon}</span>
        <div class="achievement-name">${achievement.name}</div>
        <div class="achievement-desc">${achievement.description}</div>
      </div>
    `;
  }

  function _renderRecentSubmission(submission) {
    const statusClass = submission.status === 'pass' ? 'pass' : 'fail';
    return `
      <div class="recent-item" style="cursor: pointer;" onclick="window.location.hash='#/challenge/${submission.challenge_id}'">
        <span class="recent-item-status ${statusClass}"></span>
        <span class="recent-item-title">${submission.challenge_title}</span>
        <span class="recent-item-lang">${submission.language}</span>
        <span class="recent-item-time">${submission.time}</span>
      </div>
    `;
  }

  function _renderSkeleton() {
    return `
      <div class="progress-dashboard">
        <div class="progress-header">
          <div class="skeleton skeleton-title" style="width: 200px;"></div>
          <div class="skeleton skeleton-text" style="width: 300px;"></div>
        </div>
        <div class="stats-grid">
          ${Array(4).fill('<div class="stat-card"><div class="skeleton" style="width: 60px; height: 36px; margin: 0 auto 8px;"></div><div class="skeleton skeleton-text" style="width: 80px; margin: 0 auto;"></div></div>').join('')}
        </div>
        <div class="chart-section">
          <div class="chart-card"><div class="skeleton" style="height: 160px;"></div></div>
          <div class="chart-card"><div class="skeleton" style="height: 160px;"></div></div>
        </div>
      </div>
    `;
  }

  return {
    render,
  };
})();

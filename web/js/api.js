/* ============================================
   CodeArena - API Client
   ============================================ */

const API = (() => {
  const BASE_URL = '/api/v1';
  const TIMEOUT = 30000;

  let _requestCount = 0;
  const _listeners = [];

  function _onRequestChange(fn) {
    _listeners.push(fn);
  }

  function _notifyListeners() {
    const loading = _requestCount > 0;
    _listeners.forEach(fn => fn(loading));
  }

  async function _request(method, path, body = null, options = {}) {
    _requestCount++;
    _notifyListeners();

    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), options.timeout || TIMEOUT);

    const config = {
      method,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      signal: controller.signal,
    };

    if (body && method !== 'GET') {
      config.body = JSON.stringify(body);
    }

    try {
      const response = await fetch(`${BASE_URL}${path}`, config);
      clearTimeout(timeoutId);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        const error = new Error(errorData.message || _getErrorMessage(response.status));
        error.status = response.status;
        error.data = errorData;
        throw error;
      }

      if (response.status === 204) {
        return null;
      }

      return await response.json();
    } catch (err) {
      clearTimeout(timeoutId);
      if (err.name === 'AbortError') {
        throw new Error('Request timed out. Please try again.');
      }
      if (err.message === 'Failed to fetch') {
        throw new Error('Network error. Please check your connection.');
      }
      throw err;
    } finally {
      _requestCount--;
      _notifyListeners();
    }
  }

  function _getErrorMessage(status) {
    const messages = {
      400: 'Invalid request. Please check your input.',
      401: 'Authentication required. Please log in.',
      403: 'You do not have permission to perform this action.',
      404: 'The requested resource was not found.',
      429: 'Too many requests. Please wait a moment.',
      500: 'Server error. Please try again later.',
      502: 'Server is temporarily unavailable.',
      503: 'Service is temporarily unavailable.',
    };
    return messages[status] || 'An unexpected error occurred.';
  }

  // --- Challenge APIs ---

  async function getChallenges(filters = {}) {
    const params = new URLSearchParams();
    if (filters.difficulty) params.append('difficulty', filters.difficulty);
    if (filters.category) params.append('category', filters.category);
    if (filters.search) params.append('search', filters.search);
    if (filters.page) params.append('page', filters.page);
    if (filters.limit) params.append('limit', filters.limit);
    if (filters.sort) params.append('sort', filters.sort);
    const query = params.toString();
    return _request('GET', `/challenges${query ? '?' + query : ''}`);
  }

  async function getChallenge(id) {
    return _request('GET', `/challenges/${id}`);
  }

  async function getCategories() {
    return _request('GET', '/categories');
  }

  // --- Code Execution APIs ---

  async function executeCode(code, language, testCases, challengeId = null) {
    return _request('POST', '/execute', {
      code,
      language,
      test_cases: testCases,
      challenge_id: challengeId,
    }, { timeout: 60000 });
  }

  async function submitCode(code, language, challengeId) {
    return _request('POST', `/challenges/${challengeId}/submit`, {
      code,
      language,
    }, { timeout: 120000 });
  }

  // --- Progress APIs ---

  async function getProgress() {
    return _request('GET', '/progress');
  }

  async function updateProgress(challengeId, data) {
    return _request('PUT', `/progress/${challengeId}`, data);
  }

  async function getAchievements() {
    return _request('GET', '/achievements');
  }

  async function getStats() {
    return _request('GET', '/stats');
  }

  async function getRecentSubmissions(limit = 10) {
    return _request('GET', `/submissions?limit=${limit}`);
  }

  // --- AI Mentor APIs ---

  async function aiReview(code, language) {
    return _request('POST', '/ai/review', { code, language }, { timeout: 60000 });
  }

  async function aiHint(challengeId, hintLevel = 1) {
    return _request('POST', '/ai/hint', { challenge_id: challengeId, hint_level: hintLevel }, { timeout: 30000 });
  }

  async function aiExplain(code, error) {
    return _request('POST', '/ai/explain', { code, error }, { timeout: 30000 });
  }

  // --- Settings APIs ---

  async function getSettings() {
    return _request('GET', '/settings');
  }

  async function saveSettings(settings) {
    return _request('PUT', '/settings', settings);
  }

  // --- Mock Data (for demo when no backend) ---

  const mockChallenges = [
    {
      id: 'two-sum',
      title: 'Two Sum',
      difficulty: 'Easy',
      category: 'Arrays',
      description: 'Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.\n\nYou may assume that each input would have exactly one solution, and you may not use the same element twice.\n\nYou can return the answer in any order.',
      examples: [
        { input: 'nums = [2,7,11,15], target = 9', output: '[0,1]', explanation: 'Because nums[0] + nums[1] == 9, we return [0, 1].' },
        { input: 'nums = [3,2,4], target = 6', output: '[1,2]' },
        { input: 'nums = [3,3], target = 6', output: '[0,1]' },
      ],
      constraints: ['2 <= nums.length <= 10^4', '-10^9 <= nums[i] <= 10^9', '-10^9 <= target <= 10^9'],
      test_cases: [
        { input: { nums: [2, 7, 11, 15], target: 9 }, expected: [0, 1] },
        { input: { nums: [3, 2, 4], target: 6 }, expected: [1, 2] },
        { input: { nums: [3, 3], target: 6 }, expected: [0, 1] },
      ],
      hints: [
        'Try using a hash map to store the numbers you have seen so far.',
        'For each number, check if (target - current) exists in the hash map.',
        'The hash map approach gives O(n) time complexity with O(n) space.',
      ],
      acceptance: '52.8%',
      completed: false,
    },
    {
      id: 'reverse-string',
      title: 'Reverse String',
      difficulty: 'Easy',
      category: 'Strings',
      description: 'Write a function that reverses a string. The input string is given as an array of characters `s`. You must do this by modifying the input array in-place with O(1) extra memory.',
      examples: [
        { input: 's = ["h","e","l","l","o"]', output: '["o","l","l","e","h"]' },
        { input: 's = ["H","a","n","n","a","h"]', output: '["h","a","n","n","a","H"]' },
      ],
      constraints: ['1 <= s.length <= 10^5', 's[i] is a printable ascii character'],
      test_cases: [
        { input: { s: ['h', 'e', 'l', 'l', 'o'] }, expected: ['o', 'l', 'l', 'e', 'h'] },
        { input: { s: ['H', 'a', 'n', 'n', 'a', 'h'] }, expected: ['h', 'a', 'n', 'n', 'a', 'H'] },
      ],
      hints: [
        'Try using two pointers, one from the start and one from the end.',
        'Swap the characters at the two pointers and move them towards the center.',
      ],
      acceptance: '78.2%',
      completed: true,
    },
    {
      id: 'valid-parentheses',
      title: 'Valid Parentheses',
      difficulty: 'Easy',
      category: 'Stack',
      description: 'Given a string `s` containing just the characters `(`, `)`, `{`, `}`, `[` and `]`, determine if the input string is valid.\n\nAn input string is valid if:\n1. Open brackets must be closed by the same type of brackets.\n2. Open brackets must be closed in the correct order.\n3. Every close bracket has a corresponding open bracket of the same type.',
      examples: [
        { input: 's = "()"', output: 'true' },
        { input: 's = "()[]{}"', output: 'true' },
        { input: 's = "(]"', output: 'false' },
      ],
      constraints: ['1 <= s.length <= 10^4', 's consists of parentheses only "()[]{}"'],
      test_cases: [
        { input: { s: '()' }, expected: true },
        { input: { s: '()[]{}' }, expected: true },
        { input: { s: '(]' }, expected: false },
        { input: { s: '([)]' }, expected: false },
        { input: { s: '{[]}' }, expected: true },
      ],
      hints: [
        'Use a stack data structure to keep track of opening brackets.',
        'When you encounter a closing bracket, check if it matches the top of the stack.',
      ],
      acceptance: '41.5%',
      completed: false,
    },
    {
      id: 'longest-substring',
      title: 'Longest Substring Without Repeating Characters',
      difficulty: 'Medium',
      category: 'Sliding Window',
      description: 'Given a string `s`, find the length of the longest substring without repeating characters.',
      examples: [
        { input: 's = "abcabcbb"', output: '3', explanation: 'The answer is "abc", with the length of 3.' },
        { input: 's = "bbbbb"', output: '1', explanation: 'The answer is "b", with the length of 1.' },
        { input: 's = "pwwkew"', output: '3', explanation: 'The answer is "wke", with the length of 3.' },
      ],
      constraints: ['0 <= s.length <= 5 * 10^4', 's consists of English letters, digits, symbols and spaces'],
      test_cases: [
        { input: { s: 'abcabcbb' }, expected: 3 },
        { input: { s: 'bbbbb' }, expected: 1 },
        { input: { s: 'pwwkew' }, expected: 3 },
        { input: { s: '' }, expected: 0 },
        { input: { s: 'au' }, expected: 2 },
      ],
      hints: [
        'Consider using a sliding window approach with two pointers.',
        'Use a hash set or hash map to track characters in the current window.',
        'Move the left pointer when a duplicate is found, updating the map accordingly.',
      ],
      acceptance: '34.1%',
      completed: false,
    },
    {
      id: 'merge-intervals',
      title: 'Merge Intervals',
      difficulty: 'Medium',
      category: 'Arrays',
      description: 'Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.',
      examples: [
        { input: 'intervals = [[1,3],[2,6],[8,10],[15,18]]', output: '[[1,6],[8,10],[15,18]]', explanation: 'Since intervals [1,3] and [2,6] overlap, merge them into [1,6].' },
        { input: 'intervals = [[1,4],[4,5]]', output: '[[1,5]]', explanation: 'Intervals [1,4] and [4,5] are considered overlapping.' },
      ],
      constraints: ['1 <= intervals.length <= 10^4', 'intervals[i].length == 2', '0 <= start_i <= end_i <= 10^4'],
      test_cases: [
        { input: { intervals: [[1, 3], [2, 6], [8, 10], [15, 18]] }, expected: [[1, 6], [8, 10], [15, 18]] },
        { input: { intervals: [[1, 4], [4, 5]] }, expected: [[1, 5]] },
      ],
      hints: [
        'Sort the intervals by their start time first.',
        'Iterate through sorted intervals and merge with the last interval in the result if they overlap.',
      ],
      acceptance: '46.7%',
      completed: false,
    },
    {
      id: 'binary-tree-level-order',
      title: 'Binary Tree Level Order Traversal',
      difficulty: 'Medium',
      category: 'Trees',
      description: 'Given the `root` of a binary tree, return the level order traversal of its nodes\' values. (i.e., from left to right, level by level).',
      examples: [
        { input: 'root = [3,9,20,null,null,15,7]', output: '[[3],[9,20],[15,7]]' },
        { input: 'root = [1]', output: '[[1]]' },
        { input: 'root = []', output: '[]' },
      ],
      constraints: ['The number of nodes in the tree is in the range [0, 2000]', '-1000 <= Node.val <= 1000'],
      test_cases: [
        { input: { root: [3, 9, 20, null, null, 15, 7] }, expected: [[3], [9, 20], [15, 7]] },
        { input: { root: [1] }, expected: [[1]] },
        { input: { root: [] }, expected: [] },
      ],
      hints: [
        'Use BFS (breadth-first search) with a queue.',
        'Process nodes level by level, tracking the size of each level.',
      ],
      acceptance: '63.2%',
      completed: true,
    },
    {
      id: 'trapping-rain-water',
      title: 'Trapping Rain Water',
      difficulty: 'Hard',
      category: 'Two Pointers',
      description: 'Given `n` non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.',
      examples: [
        { input: 'height = [0,1,0,2,1,0,1,3,2,1,2,1]', output: '6', explanation: 'The elevation map is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water are being trapped.' },
        { input: 'height = [4,2,0,3,2,5]', output: '9' },
      ],
      constraints: ['n == height.length', '1 <= n <= 2 * 10^4', '0 <= height[i] <= 10^5'],
      test_cases: [
        { input: { height: [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1] }, expected: 6 },
        { input: { height: [4, 2, 0, 3, 2, 5] }, expected: 9 },
        { input: { height: [1, 0, 1] }, expected: 1 },
      ],
      hints: [
        'Think about how water is trapped: it needs a higher boundary on both sides.',
        'The two-pointer approach can solve this in O(n) time with O(1) space.',
        'Track the maximum height from left and right as you move pointers inward.',
      ],
      acceptance: '58.9%',
      completed: false,
    },
    {
      id: 'merge-k-sorted-lists',
      title: 'Merge k Sorted Lists',
      difficulty: 'Hard',
      category: 'Heap',
      description: 'You are given an array of `k` linked-lists `lists`, each linked-list is sorted in ascending order.\n\nMerge all the linked-lists into one sorted linked-list and return it.',
      examples: [
        { input: 'lists = [[1,4,5],[1,3,4],[2,6]]', output: '[1,1,2,3,4,4,5,6]' },
        { input: 'lists = []', output: '[]' },
        { input: 'lists = [[]]', output: '[]' },
      ],
      constraints: ['k == lists.length', '0 <= k <= 10^4', '0 <= lists[i].length <= 500', '-10^4 <= lists[i][j] <= 10^4'],
      test_cases: [
        { input: { lists: [[1, 4, 5], [1, 3, 4], [2, 6]] }, expected: [1, 1, 2, 3, 4, 4, 5, 6] },
        { input: { lists: [] }, expected: [] },
      ],
      hints: [
        'A min-heap (priority queue) is the classic approach for this problem.',
        'Push the first element of each list into the heap, then repeatedly extract the minimum.',
      ],
      acceptance: '49.3%',
      completed: false,
    },
  ];

  const mockCategories = ['Arrays', 'Strings', 'Stack', 'Sliding Window', 'Trees', 'Two Pointers', 'Heap', 'Dynamic Programming', 'Graph', 'Math'];

  const mockProgress = {
    total_completed: 2,
    total_challenges: 8,
    streak: 5,
    accuracy: 72.5,
    difficulty_distribution: { easy: 2, medium: 0, hard: 0 },
    category_progress: {
      Arrays: 0, Strings: 1, Stack: 0, 'Sliding Window': 0,
      Trees: 1, 'Two Pointers': 0, Heap: 0,
    },
    recent_submissions: [
      { challenge_id: 'binary-tree-level-order', challenge_title: 'Binary Tree Level Order Traversal', status: 'pass', language: 'python', time: '2 hours ago' },
      { challenge_id: 'reverse-string', challenge_title: 'Reverse String', status: 'pass', language: 'javascript', time: '5 hours ago' },
      { challenge_id: 'two-sum', challenge_title: 'Two Sum', status: 'fail', language: 'python', time: '1 day ago' },
      { challenge_id: 'valid-parentheses', challenge_title: 'Valid Parentheses', status: 'fail', language: 'go', time: '2 days ago' },
      { challenge_id: 'longest-substring', challenge_title: 'Longest Substring Without Repeating Characters', status: 'fail', language: 'rust', time: '3 days ago' },
    ],
    language_usage: { python: 45, javascript: 30, go: 15, rust: 10 },
    daily_activity: [0, 1, 2, 0, 1, 3, 1, 0, 2, 1, 0, 0, 1, 2, 3, 1, 0, 0, 1, 2, 0, 1, 0, 0, 1, 3, 2, 1],
  };

  const mockAchievements = [
    { id: 'first-solve', name: 'First Blood', description: 'Complete your first challenge', icon: '\uD83C\uDFC6', unlocked: true },
    { id: 'streak-3', name: 'On Fire', description: '3-day solving streak', icon: '\uD83D\uDD25', unlocked: true },
    { id: 'streak-7', name: 'Unstoppable', description: '7-day solving streak', icon: '\u26A1', unlocked: false },
    { id: 'five-easy', name: 'Warm Up', description: 'Complete 5 Easy challenges', icon: '\uD83C\uDF31', unlocked: false },
    { id: 'five-medium', name: 'Problem Solver', description: 'Complete 5 Medium challenges', icon: '\uD83E\uDDE9', unlocked: false },
    { id: 'first-hard', name: 'Fearless', description: 'Complete a Hard challenge', icon: '\uD83D\uDC80', unlocked: false },
    { id: 'polyglot', name: 'Polyglot', description: 'Solve in 3+ languages', icon: '\uD83C\uDF10', unlocked: true },
    { id: 'speed-demon', name: 'Speed Demon', description: 'Solve in under 1 minute', icon: '\u23F1\uFE0F', unlocked: false },
    { id: 'perfect-10', name: 'Perfect Ten', description: 'Complete 10 challenges', icon: '\uD83D\uDCAF', unlocked: false },
    { id: 'night-owl', name: 'Night Owl', description: 'Solve after midnight', icon: '\uD83E\uDD89', unlocked: false },
    { id: 'helper', name: 'Helpful', description: 'Use AI mentor 10 times', icon: '\uD83E\uDD16', unlocked: false },
    { id: 'no-hints', name: 'Solo Warrior', description: 'Solve 5 challenges without hints', icon: '\uD83D\uDEE1\uFE0F', unlocked: false },
  ];

  // Mock API methods for demo mode
  function isMockMode() {
    return true; // Set to false when backend is available
  }

  async function getMockChallenges(filters = {}) {
    let challenges = [...mockChallenges];

    if (filters.difficulty && filters.difficulty !== 'All') {
      challenges = challenges.filter(c => c.difficulty.toLowerCase() === filters.difficulty.toLowerCase());
    }
    if (filters.category && filters.category !== 'All') {
      challenges = challenges.filter(c => c.category === filters.category);
    }
    if (filters.search) {
      const q = filters.search.toLowerCase();
      challenges = challenges.filter(c =>
        c.title.toLowerCase().includes(q) ||
        c.category.toLowerCase().includes(q) ||
        c.description.toLowerCase().includes(q)
      );
    }

    return { challenges, total: challenges.length, page: 1, limit: 50 };
  }

  async function getMockChallenge(id) {
    const challenge = mockChallenges.find(c => c.id === id);
    if (!challenge) throw new Error('Challenge not found');
    return challenge;
  }

  async function getMockCategories() {
    return { categories: mockCategories };
  }

  async function getMockProgress() {
    return mockProgress;
  }

  async function getMockAchievements() {
    return { achievements: mockAchievements };
  }

  async function getMockStats() {
    return {
      total_solved: 2,
      total_attempted: 5,
      streak: 5,
      accuracy: 72.5,
      rank: 1247,
    };
  }

  async function mockExecuteCode(code, language, testCases) {
    // Simulate execution delay
    await new Promise(resolve => setTimeout(resolve, 800 + Math.random() * 1200));

    const results = testCases.map((tc, i) => {
      const passed = Math.random() > 0.3; // 70% pass rate for demo
      return {
        test_case: i + 1,
        input: JSON.stringify(tc.input),
        expected: JSON.stringify(tc.expected),
        actual: passed ? JSON.stringify(tc.expected) : 'undefined',
        passed,
        execution_time: (Math.random() * 100 + 10).toFixed(2) + 'ms',
      };
    });

    return {
      results,
      total_tests: testCases.length,
      passed_tests: results.filter(r => r.passed).length,
      execution_time: results.reduce((sum, r) => sum + parseFloat(r.execution_time), 0).toFixed(2) + 'ms',
    };
  }

  async function mockAIReview(code, language) {
    await new Promise(resolve => setTimeout(resolve, 1500 + Math.random() * 1000));

    return {
      review: `## Code Review\n\n### Overall Assessment\nYour code is **well-structured** and follows good practices. Here are some observations:\n\n### Strengths\n- Clean function signature\n- Proper variable naming\n- Good use of built-in methods\n\n### Suggestions\n1. Consider adding input validation at the beginning of the function\n2. You could improve time complexity by using a hash map approach\n3. Add edge case handling for empty inputs\n\n### Code Quality: 7/10\n\n<suggestion>\n\`\`\`${language}\n// Consider this optimized approach:\nfunction optimized(input) {\n  const map = new Map();\n  for (let i = 0; i < input.length; i++) {\n    const complement = target - input[i];\n    if (map.has(complement)) return [map.get(complement), i];\n    map.set(input[i], i);\n  }\n}\n\`\`\`\n</suggestion>`,
    };
  }

  async function mockAIHint(challengeId, hintLevel) {
    await new Promise(resolve => setTimeout(resolve, 800 + Math.random() * 500));

    const challenge = mockChallenges.find(c => c.id === challengeId);
    if (!challenge || !challenge.hints || hintLevel > challenge.hints.length) {
      return { hint: 'No more hints available. Try solving it on your own!', hint_level: hintLevel };
    }

    return {
      hint: challenge.hints[hintLevel - 1],
      hint_level: hintLevel,
      total_hints: challenge.hints.length,
    };
  }

  async function mockAIExplain(code, error) {
    await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 800));

    return {
      explanation: `## Error Explanation\n\n<warning>\nThe error occurs because of a **type mismatch** in your code.\n</warning>\n\n### What happened\n\`${error || 'TypeError: Cannot read property of undefined'}\`\n\nThis typically happens when:\n1. Trying to access a property on \`undefined\` or \`null\`\n2. The array index is out of bounds\n3. A function returns undefined instead of the expected value\n\n### How to fix\n\`\`\`\n// Add a null check before accessing the property:\nif (result !== undefined && result !== null) {\n  console.log(result.value);\n}\n\`\`\`\n\n### Tip\nAlways validate your inputs and check for edge cases like empty arrays or undefined values.`,
    };
  }

  // Public API - uses mock when in demo mode
  return {
    _onRequestChange,
    isMockMode,

    getChallenges: isMockMode() ? getMockChallenges : getChallenges,
    getChallenge: isMockMode() ? getMockChallenge : getChallenge,
    getCategories: isMockMode() ? getMockCategories : getCategories,

    executeCode: isMockMode() ? mockExecuteCode : executeCode,
    submitCode,

    getProgress: isMockMode() ? getMockProgress : getProgress,
    updateProgress,
    getAchievements: isMockMode() ? getMockAchievements : getAchievements,
    getStats: isMockMode() ? getMockStats : getStats,
    getRecentSubmissions,

    aiReview: isMockMode() ? mockAIReview : aiReview,
    aiHint: isMockMode() ? mockAIHint : aiHint,
    aiExplain: isMockMode() ? mockAIExplain : aiExplain,

    getSettings,
    saveSettings,
  };
})();

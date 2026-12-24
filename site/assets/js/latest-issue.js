const dayInMilliseconds = 24 * 60 * 60 * 1000;
const beijingOffsetInMilliseconds = 8 * 60 * 60 * 1000;

const feeds = {
  ai: {
    endpoint: 'https://news.junyanwang77.com/latest.json',
    prefix: 'daily-ai-briefing',
    maxAgeDays: 2,
  },
  biomed: {
    endpoint: 'https://biomed.junyanwang77.com/latest.json',
    prefix: 'daily-biomed-briefing',
    maxAgeDays: 4,
  },
};

async function readIssue(response, expectedUrl) {
  if (response.status !== 200 || response.url !== expectedUrl ||
      response.headers.get('content-type')?.split(';')[0].trim().toLowerCase() !== 'application/json') {
    return;
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder('utf-8', { fatal: true });
  let size = 0;
  let text = '';
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > 2048) {
      void reader.cancel().catch(() => {});
      return;
    }
    text += decoder.decode(value, { stream: true });
  }
  return JSON.parse(text + decoder.decode());
}

function isRecentIssue(issue, feed) {
  if (issue?.version !== 1 || typeof issue.date !== 'string' ||
      !/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(issue.date) ||
      typeof issue.title !== 'string' || !issue.title.trim() || issue.title.length > 80 ||
      /[<>\u0000-\u001f\u007f]/.test(issue.title) ||
      issue.path !== `archive/${issue.date.slice(0, 7)}/${feed.prefix}-${issue.date}-mobile.html`) {
    return false;
  }

  const date = new Date(`${issue.date}T00:00:00Z`);
  if (!Number.isFinite(date.getTime()) || date.toISOString().slice(0, 10) !== issue.date) return false;

  const todayInBeijing = new Date(Date.now() + beijingOffsetInMilliseconds).toISOString().slice(0, 10);
  const age = Date.parse(todayInBeijing) - date.getTime();
  return age >= 0 && age <= feed.maxAgeDays * dayInMilliseconds;
}

async function showLatestIssue(issueLabel, feed) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 2500);
  try {
    const response = await fetch(feed.endpoint, {
      cache: 'no-cache', credentials: 'omit', redirect: 'error', signal: controller.signal,
    });
    const issue = await readIssue(response, feed.endpoint);
    if (controller.signal.aborted || !isRecentIssue(issue, feed)) return;

    const time = issueLabel.querySelector('time');
    time.dateTime = issue.date;
    time.textContent = issue.date.replaceAll('-', '.');
    issueLabel.hidden = false;
  } catch {
    // Keep the date hidden when the metadata is unavailable or invalid.
  } finally {
    clearTimeout(timeout);
  }
}

document.querySelectorAll('.latest-issue[data-issue-feed]').forEach((label) => {
  const feed = feeds[label.dataset.issueFeed];
  if (feed) void showLatestIssue(label, feed);
});

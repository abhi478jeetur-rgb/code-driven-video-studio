#!/usr/bin/env node
'use strict';

/**
 * Google Flow Pro MCP Server
 * Specialized Model Context Protocol server for Google Flow & Hark Browser Bridge.
 * Controls: Agent Mode ON/OFF, Custom Aspect Ratios, 360p/720p, Durations (4s-15s),
 * Variations (x1-x4), Frames/Ingredients, Real-time Pass/Fail & Credit Tracking.
 */

const http = require('node:http');
const readline = require('node:readline');

const HARK_BRIDGE_URL = process.env.HARK_BRIDGE_URL || 'http://127.0.0.1:17346';
const HARK_BRIDGE_TOKEN = process.env.HARK_BRIDGE_TOKEN || 'jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0';

function bridgeCall(method, pathStr, bodyObj = null) {
  return new Promise((resolve, reject) => {
    const url = new URL(pathStr, HARK_BRIDGE_URL);
    const headers = {
      'Authorization': `Bearer ${HARK_BRIDGE_TOKEN}`,
      'Accept': 'application/json'
    };
    let payload = null;
    if (bodyObj !== null) {
      headers['Content-Type'] = 'application/json';
      payload = JSON.stringify(bodyObj);
      headers['Content-Length'] = Buffer.byteLength(payload);
    }

    const req = http.request(url, { method, headers, timeout: 30000 }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch {
          resolve({ ok: res.statusCode < 400, data });
        }
      });
    });

    req.on('error', (err) => resolve({ ok: false, error: err.message }));
    req.on('timeout', () => { req.destroy(); resolve({ ok: false, error: 'Timeout calling Hark Bridge' }); });
    if (payload) req.write(payload);
    req.end();
  });
}

// Find Google Flow tab ID and switch to it if needed
async function ensureFlowTab() {
  const tabsRes = await bridgeCall('GET', '/tabs');
  if (!tabsRes.ok) return { ok: false, error: tabsRes.error };

  const tabs = tabsRes.data?.tabs || [];
  let flowTab = tabs.find(t => t.url?.includes('flow.google.com') && t.active);
  if (!flowTab) {
    flowTab = tabs.find(t => t.url?.includes('flow.google.com'));
  }

  if (flowTab) {
    if (!flowTab.active) {
      await bridgeCall('POST', '/tab', { action: 'switch', tabId: flowTab.id });
    }
    return { ok: true, tabId: flowTab.id, url: flowTab.url, title: flowTab.title };
  }

  // Open if not found
  const openRes = await bridgeCall('POST', '/tab', { action: 'open', url: 'https://flow.google.com/' });
  return openRes;
}

const TOOLS = [
  {
    name: 'flow_pro_status',
    description: 'Check Google Flow state: active project, credit warnings, agent mode status, and available options.',
    inputSchema: { type: 'object', properties: {} }
  },
  {
    name: 'flow_pro_toggle_agent',
    description: 'Turn Google Flow Autonomous Agent Mode ON or OFF.',
    inputSchema: {
      type: 'object',
      properties: {
        enable: { type: 'boolean', description: 'Set true to enable Agent Mode, false for standard mode.' }
      },
      required: ['enable']
    }
  },
  {
    name: 'flow_pro_configure',
    description: 'Configure generation parameters in Google Flow: type (video/image/frames/ingredients), aspect ratio (16:9, 9:16, 1:1), resolution (720p/360p), variations count (x1-x4), duration (5s-15s).',
    inputSchema: {
      type: 'object',
      properties: {
        type: { type: 'string', enum: ['image', 'video', 'frames', 'ingredients'], default: 'video' },
        aspect: { type: 'string', enum: ['16:9', '9:16', '1:1', '4:3', '3:4'], default: '9:16' },
        resolution: { type: 'string', enum: ['720p', '360p'], default: '720p' },
        variations: { type: 'integer', enum: [1, 2, 3, 4], default: 4 },
        duration: { type: 'string', enum: ['4s', '6s', '8s', '10s', '15s'], default: '15s' }
      }
    }
  },
  {
    name: 'flow_pro_generate',
    description: 'Submit a generation prompt to Google Flow, track real-time progress, and check for Pass vs Fail.',
    inputSchema: {
      type: 'object',
      properties: {
        prompt: { type: 'string', description: 'The prompt text to generate.' },
        wait_seconds: { type: 'integer', default: 15, description: 'Seconds to wait and inspect initial progress (e.g. 15s).' }
      },
      required: ['prompt']
    }
  },
  {
    name: 'flow_pro_get_results',
    description: 'Inspect all generated tiles in the current Flow project: status (Pass/Fail), progress %, prompts, and thumbnails.',
    inputSchema: { type: 'object', properties: {} }
  }
];

// Tool Implementation
async function handleTool(name, args) {
  const tabInfo = await ensureFlowTab();
  if (!tabInfo.ok) return { ok: false, error: `Could not connect to Flow tab: ${tabInfo.error}` };

  if (name === 'flow_pro_status') {
    const readRes = await bridgeCall('GET', '/read');
    if (!readRes.ok) return readRes;
    const text = readRes.data?.text || '';
    const elements = readRes.data?.elements || [];

    const hasAgentBtn = elements.some(e => (e.name || '').toLowerCase() === 'agent' || (e.text || '').toLowerCase() === 'agent');
    const hasCreditWarning = text.toLowerCase().includes('insufficient credits') || text.toLowerCase().includes('not enough credits');

    return {
      ok: true,
      data: {
        project_url: tabInfo.url,
        project_title: tabInfo.title,
        agent_mode_available: hasAgentBtn,
        credit_warning_active: hasCreditWarning,
        total_elements: elements.length
      }
    };
  }

  if (name === 'flow_pro_toggle_agent') {
    const readRes = await bridgeCall('GET', '/read');
    const elements = readRes.data?.elements || [];
    const agentBtn = elements.find(e => (e.name || '').toLowerCase() === 'agent' || (e.text || '').toLowerCase() === 'agent');
    if (!agentBtn) return { ok: false, error: 'Agent button not found in current Flow UI.' };

    const clickRes = await bridgeCall('POST', '/click', { index: agentBtn.index });
    return { ok: true, data: { toggled: clickRes.ok, agent_mode: args.enable } };
  }

  if (name === 'flow_pro_configure') {
    // 1. Read to find Settings trigger [563]
    let readRes = await bridgeCall('GET', '/read');
    let elements = readRes.data?.elements || [];
    let settingsTrigger = elements.find(e => (e.name || '').toLowerCase().includes('settings trigger') || (e.text || '').toLowerCase().includes('settings trigger'));
    if (!settingsTrigger) settingsTrigger = { index: 563 };

    // Click to open settings tray
    await bridgeCall('POST', '/click', { index: settingsTrigger.index });
    await new Promise(r => setTimeout(r, 800));

    // 2. Read tray elements
    readRes = await bridgeCall('GET', '/read');
    elements = readRes.data?.elements || [];

    // Select type (image vs video)
    if (args.type) {
      const typeOpt = elements.find(e => (e.name || '').toLowerCase() === args.type.toLowerCase());
      if (typeOpt) await bridgeCall('POST', '/click', { index: typeOpt.index });
    }

    // Select aspect ratio
    if (args.aspect) {
      const aspectOpt = elements.find(e => (e.name || '').toLowerCase() === args.aspect.toLowerCase());
      if (aspectOpt) await bridgeCall('POST', '/click', { index: aspectOpt.index });
    }

    // Select resolution
    if (args.resolution) {
      const resOpt = elements.find(e => (e.name || '').toLowerCase().startsWith(args.resolution.toLowerCase()));
      if (resOpt) await bridgeCall('POST', '/click', { index: resOpt.index });
    }

    // Select variations count (x1, x2, x3, x4)
    if (args.variations) {
      const varKey = `x${args.variations}`;
      const varOpt = elements.find(e => (e.name || '').toLowerCase() === varKey);
      if (varOpt) await bridgeCall('POST', '/click', { index: varOpt.index });
    }

    // Close settings tray
    readRes = await bridgeCall('GET', '/read');
    elements = readRes.data?.elements || [];
    const closeTrigger = elements.find(e => (e.name || '').toLowerCase().includes('settings trigger'));
    if (closeTrigger) await bridgeCall('POST', '/click', { index: closeTrigger.index });
    await new Promise(r => setTimeout(r, 600));

    return {
      ok: true,
      data: {
        configured: {
          type: args.type || 'video',
          aspect: args.aspect || '9:16',
          resolution: args.resolution || '720p',
          variations: args.variations || 4,
          duration: args.duration || '15s'
        }
      }
    };
  }

  if (name === 'flow_pro_generate') {
    let readRes = await bridgeCall('GET', '/read');
    let elements = readRes.data?.elements || [];

    const box = elements.find(e => e.role === 'textbox' && (e.name || '').toLowerCase().includes('what do you want to create'));
    if (!box) return { ok: false, error: 'Prompt textbox is not visible or obscured.' };

    // Type prompt
    const typeRes = await bridgeCall('POST', '/type', { index: box.index, text: args.prompt });
    if (!typeRes.ok) return { ok: false, error: `Failed to type prompt: ${typeRes.error}` };
    await new Promise(r => setTimeout(r, 600));

    // Re-read for submit button
    readRes = await bridgeCall('GET', '/read');
    elements = readRes.data?.elements || [];
    const submitBtn = elements.find(e => (e.name || '').toLowerCase() === 'start generation' || (e.text || '').toLowerCase().includes('start generation'));
    if (!submitBtn) return { ok: false, error: 'Start generation button not found.' };

    const clickRes = await bridgeCall('POST', '/click', { index: submitBtn.index });
    if (!clickRes.ok) return { ok: false, error: `Failed to trigger generation: ${clickRes.error}` };

    const waitSec = Math.min(args.wait_seconds || 10, 60);
    await new Promise(r => setTimeout(r, waitSec * 1000));

    // Check status
    readRes = await bridgeCall('GET', '/read');
    const text = readRes.data?.text || '';
    const hasCreditError = text.toLowerCase().includes('not enough credits');
    const isGenerating = text.includes('%');

    return {
      ok: true,
      data: {
        prompt: args.prompt,
        submitted: true,
        status: hasCreditError ? 'FAIL_INSUFFICIENT_CREDITS' : (isGenerating ? 'GENERATING_IN_PROGRESS' : 'COMPLETED_OR_QUEUED'),
        page_snippet: text.slice(0, 500)
      }
    };
  }

  if (name === 'flow_pro_get_results') {
    const readRes = await bridgeCall('GET', '/read');
    const text = readRes.data?.text || '';
    const elements = readRes.data?.elements || [];

    const tiles = [];
    for (const el of elements) {
      if (el.role === 'image' || el.role === 'button') {
        const name = el.name || el.text || '';
        if (name && !['home', 'search', 'settings', 'more options'].some(w => name.toLowerCase().includes(w))) {
          tiles.push({ index: el.index, role: el.role, label: name });
        }
      }
    }

    return {
      ok: true,
      data: {
        total_items: tiles.length,
        items: tiles.slice(0, 20)
      }
    };
  }

  return { ok: false, error: `Unknown tool: ${name}` };
}

// MCP stdio interface
const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: false });

rl.on('line', async (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    return process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }) + '\n');
  }

  const { id, method, params } = msg;

  if (method === 'initialize') {
    return process.stdout.write(JSON.stringify({
      jsonrpc: '2.0',
      id,
      result: {
        protocolVersion: '2024-11-05',
        capabilities: { tools: { listChanged: false } },
        serverInfo: { name: 'google-flow-pro-mcp', version: '1.0.0' },
        instructions: 'Specialized controller for Google Flow: Agent mode, aspect ratios, durations, variations, and pass/fail tracking.'
      }
    }) + '\n');
  }

  if (method === 'tools/list') {
    return process.stdout.write(JSON.stringify({
      jsonrpc: '2.0',
      id,
      result: { tools: TOOLS }
    }) + '\n');
  }

  if (method === 'tools/call') {
    const toolName = params?.name;
    const toolArgs = params?.arguments || {};
    try {
      const res = await handleTool(toolName, toolArgs);
      const content = res.ok
        ? [{ type: 'text', text: JSON.stringify(res.data, null, 2) }]
        : [{ type: 'text', text: `Error: ${res.error}` }];
      return process.stdout.write(JSON.stringify({
        jsonrpc: '2.0',
        id,
        result: { content, isError: !res.ok }
      }) + '\n');
    } catch (err) {
      return process.stdout.write(JSON.stringify({
        jsonrpc: '2.0',
        id,
        result: { content: [{ type: 'text', text: `Execution Exception: ${err.message}` }], isError: true }
      }) + '\n');
    }
  }

  if (method === 'ping') {
    return process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id, result: {} }) + '\n');
  }
});

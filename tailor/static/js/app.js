/**
 * Lumen AgentOps - Web App Client Script
 * Handles WebSocket telemetry streaming, real-time Chart.js rendering, and fault injection API calls.
 * AI Avatar Assistant Integration
 */

document.addEventListener('DOMContentLoaded', () => {
  initCharts();
  connectWebSocket();
  initAvatarAssistant();
});

let uvChart, chemChart;
let ws;
const MAX_DATA_POINTS = 30;

// Data arrays for Chart.js
const labels = [];
const uvIntensityData = [];
const uvPowerData = [];
const phData = [];
const condData = [];

// Avatar Assistant State
let isChatOpen = false;
let avatarResponses = [
  "I'm monitoring all systems. Everything looks optimal!",
  "UV intensity is within safe parameters.",
  "Would you like me to explain any of the metrics?",
  "I can help troubleshoot any issues you're experiencing.",
  "System health is at 100%. Great job maintaining the press!"
];

function initAvatarAssistant() {
  const avatar = document.getElementById('avatarAssistant');
  const avatarImage = document.getElementById('avatarImage');
  
  // Click handler to toggle chat
  avatar.addEventListener('click', toggleChat);
  
  // Add hover effects
  avatar.addEventListener('mouseenter', () => {
    updateAvatarSpeech(getContextualMessage());
  });

  // Periodic avatar reactions to system state
  setInterval(() => {
    if (!isChatOpen) {
      avatarReactToSystem();
    }
  }, 15000); // React every 15 seconds

  // Avatar idle animations
  setInterval(() => {
    if (!isChatOpen) {
      avatarImage.style.transform = `scale(${1 + Math.random() * 0.05})`;
      setTimeout(() => {
        avatarImage.style.transform = 'scale(1)';
      }, 200);
    }
  }, 5000);
}

function toggleChat() {
  isChatOpen = !isChatOpen;
  const chatInterface = document.getElementById('chatInterface');
  const avatarAssistant = document.getElementById('avatarAssistant');
  
  if (isChatOpen) {
    chatInterface.classList.remove('hidden');
    avatarAssistant.style.display = 'none';
    document.getElementById('chatInput').focus();
  } else {
    chatInterface.classList.add('hidden');
    avatarAssistant.style.display = 'block';
  }
}

function updateAvatarSpeech(message) {
  const speechContent = document.getElementById('speechContent');
  speechContent.textContent = message;
}

function getContextualMessage() {
  // Get latest telemetry data to provide contextual messages
  const messages = [
    "💡 All systems are running smoothly!",
    "🔍 Click to chat with me about your process",
    "⚡ I can help optimize your UV settings",
    "📊 Want insights on your current metrics?",
    "🛠️ Need help troubleshooting?"
  ];
  return messages[Math.floor(Math.random() * messages.length)];
}

function avatarReactToSystem() {
  // React to system conditions
  const safetyBadge = document.getElementById('safetyBadge');
  const safetyState = safetyBadge?.querySelector('#safetyText')?.textContent;
  
  if (safetyState === 'CRITICAL') {
    updateAvatarSpeech("⚠️ Critical alert detected! Click to investigate");
    animateAvatarAlert();
  } else if (safetyState === 'ATTENTION') {
    updateAvatarSpeech("⚡ System needs attention. Let me help!");
  }
}

function animateAvatarAlert() {
  const avatarImage = document.getElementById('avatarImage');
  avatarImage.style.animation = 'none';
  setTimeout(() => {
    avatarImage.style.animation = 'avatarFloat 4s ease-in-out infinite, shake 0.5s';
  }, 10);
}

// Chat Functions
function handleChatKeyPress(event) {
  if (event.key === 'Enter') {
    sendChatMessage();
  }
}

function sendChatMessage() {
  const input = document.getElementById('chatInput');
  const message = input.value.trim();
  
  if (!message) return;
  
  // Add user message to chat
  addChatMessage(message, 'user');
  
  // Clear input
  input.value = '';
  
  // Show typing indicator
  showTypingIndicator();
  
  // Process message and get AI response
  setTimeout(() => {
    hideTypingIndicator();
    const response = getAIResponse(message);
    addChatMessage(response, 'assistant');
  }, 1000 + Math.random() * 1000);
}

function addChatMessage(message, sender) {
  const messagesContainer = document.getElementById('chatMessages');
  const messageDiv = document.createElement('div');
  messageDiv.className = `chat-message ${sender}`;
  
  const avatarDiv = document.createElement('div');
  avatarDiv.className = 'message-avatar';
  
  if (sender === 'assistant') {
    avatarDiv.innerHTML = '<img src="/static/images/avatar.png" alt="Lumen">';
  } else {
    avatarDiv.innerHTML = '👤';
  }
  
  const contentDiv = document.createElement('div');
  contentDiv.className = 'message-content';
  contentDiv.innerHTML = formatMessage(message);
  
  messageDiv.appendChild(avatarDiv);
  messageDiv.appendChild(contentDiv);
  messagesContainer.appendChild(messageDiv);
  
  // Scroll to bottom
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function formatMessage(message) {
  // Convert markdown-like syntax to HTML
  return message
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/\n/g, '<br>');
}

function showTypingIndicator() {
  const messagesContainer = document.getElementById('chatMessages');
  const typingDiv = document.createElement('div');
  typingDiv.className = 'chat-message assistant';
  typingDiv.id = 'typingIndicator';
  
  typingDiv.innerHTML = `
    <div class="message-avatar">
      <img src="/static/images/avatar.png" alt="Lumen">
    </div>
    <div class="message-content">
      <div class="typing-indicator">
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
      </div>
    </div>
  `;
  
  messagesContainer.appendChild(typingDiv);
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function hideTypingIndicator() {
  const indicator = document.getElementById('typingIndicator');
  if (indicator) {
    indicator.remove();
  }
}

function getAIResponse(userMessage) {
  const lowerMessage = userMessage.toLowerCase();
  
  // Context-aware responses based on keywords
  if (lowerMessage.includes('uv') || lowerMessage.includes('lamp')) {
    const uvValue = document.getElementById('valIntensity')?.textContent || '360.0';
    return `The current UV intensity is ${uvValue} mW/cm². The system maintains optimal curing power between 300-400 mW/cm². Your lamp is performing well! 💡`;
  }
  
  if (lowerMessage.includes('ph') || lowerMessage.includes('fountain') || lowerMessage.includes('dampening')) {
    const phValue = document.getElementById('valPh')?.textContent || '5.15';
    return `Fountain solution pH is currently ${phValue}. The safe range is 4.80-5.50 pH. Your water-ink balance is optimal! 🧪`;
  }
  
  if (lowerMessage.includes('temperature') || lowerMessage.includes('temp') || lowerMessage.includes('heat')) {
    const tempValue = document.getElementById('valRollerTemp')?.textContent || '20.5';
    return `Roller temperature is ${tempValue}°C, well below the 26°C limit. The cooling system is working efficiently! ❄️`;
  }
  
  if (lowerMessage.includes('speed') || lowerMessage.includes('sph')) {
    const speedValue = document.getElementById('valSpeed')?.textContent || '12,000';
    return `Press is running at ${speedValue} SPH (Sheets Per Hour). This is within nominal operating range. Everything's running smoothly! 🚀`;
  }
  
  if (lowerMessage.includes('help') || lowerMessage.includes('assist')) {
    return `I'm here to help! I can provide information about:
    
    **System Status** - Current metrics and health
    **UV Curing** - Lamp power and intensity
    **Chemistry** - pH and conductivity levels
    **Temperature** - Roller and lamp temperatures
    **Diagnostics** - Troubleshooting issues
    
    Just ask me anything! 🤖`;
  }
  
  if (lowerMessage.includes('fault') || lowerMessage.includes('error') || lowerMessage.includes('problem')) {
    const faultLabel = document.getElementById('activeFaultLabel')?.textContent || 'NONE';
    if (faultLabel === 'NONE') {
      return `Great news! There are currently no active faults in the system. All processes are operating normally. ✅`;
    } else {
      return `Active fault detected: **${faultLabel}**. The multi-agent system is working to resolve this. Check the agent console for corrective actions being taken. ⚠️`;
    }
  }
  
  if (lowerMessage.includes('health') || lowerMessage.includes('status')) {
    const health = document.getElementById('healthScore')?.textContent || '100%';
    const safety = document.getElementById('safetyText')?.textContent || 'OPTIMAL';
    return `System health is at **${health}** with safety status: **${safety}**. All telemetry parameters are within specification! 💚`;
  }
  
  if (lowerMessage.includes('optimize') || lowerMessage.includes('improve')) {
    return `For optimal performance, I recommend:
    
    1. **Monitor UV intensity** - Keep it between 350-380 mW/cm²
    2. **Maintain pH balance** - Target 5.0-5.2 pH
    3. **Watch roller temps** - Keep below 24°C for best results
    4. **Regular calibration** - Check conductivity weekly
    
    Would you like details on any of these? 📈`;
  }
  
  if (lowerMessage.includes('thank') || lowerMessage.includes('thanks')) {
    return `You're welcome! I'm always here to help monitor and optimize your UV printing process. Feel free to ask me anything! 😊`;
  }
  
  if (lowerMessage.includes('hello') || lowerMessage.includes('hi') || lowerMessage.includes('hey')) {
    return `Hello! 👋 I'm Lumen, your AI assistant for the UV printing system. How can I help you today?`;
  }
  
  // Default response
  return `I'm monitoring your UV printing system 24/7. You can ask me about:
  
  • Current system metrics
  • UV lamp performance
  • Chemistry levels (pH, conductivity)
  • Temperature monitoring
  • Fault diagnostics
  • Optimization tips
  
  What would you like to know? 🤔`;
}

// Add CSS animation for shake effect
const style = document.createElement('style');
style.textContent = `
  @keyframes shake {
    0%, 100% { transform: translateX(0) rotate(0deg); }
    25% { transform: translateX(-5px) rotate(-2deg); }
    75% { transform: translateX(5px) rotate(2deg); }
  }
`;
document.head.appendChild(style);

function initCharts() {
  // Common Chart.js styling options
  const commonOptions = {
    responsive: true,
    maintainAspectRatio: false,
    animation: false,
    plugins: {
      legend: {
        labels: { color: '#8a9bb8', font: { family: 'Inter', size: 11 } }
      }
    },
    scales: {
      x: {
        grid: { color: 'rgba(255, 255, 255, 0.05)' },
        ticks: { color: '#566782', font: { family: 'JetBrains Mono', size: 10 } }
      },
      y: {
        grid: { color: 'rgba(255, 255, 255, 0.05)' },
        ticks: { color: '#8a9bb8', font: { family: 'JetBrains Mono', size: 10 } }
      }
    }
  };

  // 1. UV Chart
  const ctxUV = document.getElementById('uvChart').getContext('2d');
  uvChart = new Chart(ctxUV, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'UV Intensity (mW/cm²)',
          data: uvIntensityData,
          borderColor: '#00f2fe',
          backgroundColor: 'rgba(0, 242, 254, 0.1)',
          fill: true,
          tension: 0.3,
          borderWidth: 2,
          pointRadius: 0
        },
        {
          label: 'Power Output (kW)',
          data: uvPowerData,
          borderColor: '#ffb703',
          borderDash: [4, 4],
          fill: false,
          tension: 0.3,
          borderWidth: 1.5,
          pointRadius: 0
        }
      ]
    },
    options: commonOptions
  });

  // 2. Chemistry Chart
  const ctxChem = document.getElementById('chemChart').getContext('2d');
  chemChart = new Chart(ctxChem, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'pH Level',
          data: phData,
          borderColor: '#ff007f',
          backgroundColor: 'rgba(255, 0, 127, 0.08)',
          fill: true,
          tension: 0.3,
          borderWidth: 2,
          yAxisID: 'y1',
          pointRadius: 0
        },
        {
          label: 'Conductivity (µS/cm)',
          data: condData,
          borderColor: '#ffb703',
          fill: false,
          tension: 0.3,
          borderWidth: 1.5,
          yAxisID: 'y2',
          pointRadius: 0
        }
      ]
    },
    options: {
      ...commonOptions,
      scales: {
        ...commonOptions.scales,
        y1: {
          type: 'linear',
          position: 'left',
          min: 4.0,
          max: 6.5,
          ticks: { color: '#ff007f' },
          grid: { color: 'rgba(255, 255, 255, 0.05)' }
        },
        y2: {
          type: 'linear',
          position: 'right',
          min: 1000,
          max: 3000,
          ticks: { color: '#ffb703' },
          grid: { drawOnChartArea: false }
        }
      }
    }
  });
}

function connectWebSocket() {
  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
  const wsUrl = `${protocol}//${window.location.host}/ws/telemetry`;

  ws = new WebSocket(wsUrl);

  ws.onopen = () => {
    console.log('Connected to Lumen AgentOps Telemetry Stream');
  };

  ws.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data);
      updateDashboard(data.telemetry, data.agent_logs);
    } catch (err) {
      console.error('Error parsing telemetry frame:', err);
    }
  };

  ws.onclose = () => {
    console.warn('WebSocket disconnected. Attempting reconnect in 2s...');
    setTimeout(connectWebSocket, 2000);
  };

  ws.onerror = (err) => {
    console.error('WebSocket error:', err);
  };
}

function updateDashboard(t, logs) {
  if (!t) return;

  // 1. Update Header Health & Safety
  document.getElementById('healthScore').textContent = `${t.system_health_pct.toFixed(1)}%`;
  
  const safetyBadge = document.getElementById('safetyBadge');
  const safetyText = document.getElementById('safetyText');
  safetyBadge.className = `status-badge ${t.safety_state}`;
  safetyText.textContent = t.safety_state;

  // 2. Update Gauges
  document.getElementById('valPower').textContent = t.power_kw.toFixed(1);
  document.getElementById('powerPct').textContent = `${t.power_pct.toFixed(1)}%`;
  
  document.getElementById('valIntensity').textContent = t.uv_intensity_mw_cm2.toFixed(1);
  document.getElementById('lampTemp').textContent = `${t.uv_lamp_temp_c.toFixed(1)}°C`;
  
  document.getElementById('valPh').textContent = t.ph.toFixed(2);
  document.getElementById('valCond').textContent = Math.round(t.conductivity_us_cm);
  document.getElementById('valRollerTemp').textContent = t.roller_temp_c.toFixed(1);
  document.getElementById('valSpeed').textContent = Math.round(t.press_speed_sph).toLocaleString();

  // 3. Update Defect & Fault status
  const defectBadge = document.getElementById('defectBadge');
  defectBadge.className = `defect-badge defect-${t.defect_status}`;
  defectBadge.textContent = t.defect_status;

  document.getElementById('defectConfidence').textContent = `Conf: ${Math.round(t.defect_confidence * 100)}%`;
  document.getElementById('activeFaultLabel').textContent = t.active_fault;

  // 4. Update Charts
  const timeStr = new Date(t.timestamp * 1000).toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });

  labels.push(timeStr);
  uvIntensityData.push(t.uv_intensity_mw_cm2);
  uvPowerData.push(t.power_kw);
  phData.push(t.ph);
  condData.push(t.conductivity_us_cm);

  if (labels.length > MAX_DATA_POINTS) {
    labels.shift();
    uvIntensityData.shift();
    uvPowerData.shift();
    phData.shift();
    condData.shift();
  }

  uvChart.update('none');
  chemChart.update('none');

  // 5. Update Agent Action Console Logs
  if (logs && logs.length > 0) {
    const consoleElem = document.getElementById('agentConsole');
    logs.forEach(log => {
      const logTime = new Date(log.timestamp * 1000).toLocaleTimeString();
      const div = document.createElement('div');
      div.className = 'log-entry';
      div.innerHTML = `
        <div><span class="log-time">[${logTime}]</span> <span class="log-agent">[${log.agent}]</span></div>
        <div class="log-action">⚡ ${log.action} -> ${log.target}</div>
        <div class="log-reason">${log.reason}</div>
      `;
      consoleElem.insertBefore(div, consoleElem.firstChild);
    });

    // Keep console log count under 50
    while (consoleElem.children.length > 50) {
      consoleElem.removeChild(consoleElem.lastChild);
    }
  }
}

// Interactive Trigger Functions
async function injectFault(faultType) {
  console.log(`Injecting Fault: ${faultType}`);
  
  if (ws && ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({
      command: 'inject_fault',
      fault_type: faultType,
      severity: 1.0,
      duration: 30.0
    }));
  } else {
    // REST Fallback
    try {
      await fetch('/api/simulator/fault', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fault_type: faultType, severity: 1.0, duration_sec: 30.0 })
      });
    } catch (err) {
      console.error('Error posting fault injection:', err);
    }
  }
}

async function resetSimulator() {
  console.log('Resetting Simulator...');
  
  if (ws && ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({ command: 'reset' }));
  } else {
    try {
      await fetch('/api/simulator/reset', { method: 'POST' });
    } catch (err) {
      console.error('Error resetting simulator:', err);
    }
  }
}

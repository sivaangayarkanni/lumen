# 🔗 Integration Guide: Embedding Gemini Agents in Your Applications

This guide shows how to integrate the Gemini multi-agent system into various application types.

---

## 📱 Integration Patterns

### Pattern 1: Direct Python Integration

**Use Case:** Python applications, Jupyter notebooks, data pipelines

```python
from simulator import query_agents, generate_agent_response

# Simple integration
def get_system_advice(user_question, current_telemetry):
    """Get AI agent advice for any question"""
    result = query_agents(user_question, current_telemetry)
    return result['final_answer']

# Usage
telemetry = get_current_telemetry()  # Your telemetry source
advice = get_system_advice("Optimize energy consumption", telemetry)
print(advice)
```

---

### Pattern 2: REST API Integration

**Use Case:** Web apps, mobile apps, external systems

#### Step 1: Add Endpoint to `main.py`

```python
from fastapi import FastAPI
from pydantic import BaseModel
from simulator import query_agents

app = FastAPI()

class AgentQueryRequest(BaseModel):
    query: str
    telemetry: dict

@app.post("/api/v1/agents/query")
async def query_multi_agents(request: AgentQueryRequest):
    """
    Execute multi-agent workflow
    
    Example request:
    {
        "query": "Check system health",
        "telemetry": {
            "power_kw": 18.2,
            "ph": 5.12,
            ...
        }
    }
    """
    result = query_agents(request.query, request.telemetry)
    return {
        "success": True,
        "answer": result['final_answer'],
        "workflow": result['workflow_path'],
        "execution_time_ms": result['execution_time_ms']
    }
```

#### Step 2: Call from Client

**JavaScript/TypeScript:**
```javascript
async function askAgents(question, telemetryData) {
    const response = await fetch('http://localhost:8000/api/v1/agents/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            query: question,
            telemetry: telemetryData
        })
    });
    
    const result = await response.json();
    console.log('Answer:', result.answer);
    console.log('Workflow:', result.workflow);
    return result;
}

// Usage
const telemetry = await fetchTelemetry();
const result = await askAgents('What is the power efficiency?', telemetry);
displayAnswer(result.answer);
```

**Python:**
```python
import requests

def ask_agents_api(question, telemetry):
    response = requests.post(
        'http://localhost:8000/api/v1/agents/query',
        json={'query': question, 'telemetry': telemetry}
    )
    return response.json()

result = ask_agents_api('Check pH balance', current_telemetry)
print(result['answer'])
```

**cURL:**
```bash
curl -X POST http://localhost:8000/api/v1/agents/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the system health?",
    "telemetry": {
      "system_health_pct": 95.5,
      "power_kw": 18.2
    }
  }'
```

---

### Pattern 3: WebSocket Streaming

**Use Case:** Real-time chat interfaces, live dashboards

#### Server Side (`main.py`)

```python
from fastapi import WebSocket
from simulator import generate_agent_response

@app.websocket("/ws/agent-chat/{agent_id}")
async def websocket_agent_chat(websocket: WebSocket, agent_id: str):
    await websocket.accept()
    
    try:
        while True:
            # Receive user message
            message = await websocket.receive_text()
            
            # Get current telemetry
            telemetry = get_current_telemetry()
            
            # Generate agent response
            response = generate_agent_response(
                agent_id=agent_id,
                user_message=message,
                telemetry_data=telemetry
            )
            
            # Send back to client
            await websocket.send_json({
                'agent': agent_id,
                'message': response,
                'timestamp': time.time()
            })
    
    except WebSocketDisconnect:
        print(f"Client disconnected from agent {agent_id}")
```

#### Client Side (JavaScript)

```javascript
class AgentChatClient {
    constructor(agentId) {
        this.ws = new WebSocket(`ws://localhost:8000/ws/agent-chat/${agentId}`);
        this.setupHandlers();
    }
    
    setupHandlers() {
        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.displayMessage(data.agent, data.message);
        };
    }
    
    sendMessage(text) {
        this.ws.send(text);
    }
    
    displayMessage(agent, message) {
        const chatBox = document.getElementById('chat-box');
        chatBox.innerHTML += `
            <div class="message agent-${agent}">
                <strong>${agent}:</strong> ${message}
            </div>
        `;
    }
}

// Usage
const voltChat = new AgentChatClient('volt');
voltChat.sendMessage('What is our power efficiency?');
```

---

### Pattern 4: Chatbot Widget Integration

**Use Case:** Embed in existing web applications

```html
<!-- Add to your HTML -->
<div id="agent-chat-widget"></div>

<script src="agent-widget.js"></script>
<script>
    AgentWidget.init({
        containerId: 'agent-chat-widget',
        apiEndpoint: 'http://localhost:8000',
        defaultAgent: 'maestro',
        telemetrySource: () => fetchCurrentTelemetry(),
        theme: 'dark'
    });
</script>
```

**`agent-widget.js`:**
```javascript
const AgentWidget = {
    init(config) {
        this.config = config;
        this.render();
        this.setupEventListeners();
    },
    
    render() {
        const container = document.getElementById(this.config.containerId);
        container.innerHTML = `
            <div class="agent-widget ${this.config.theme}">
                <div class="agent-header">
                    <select id="agent-selector">
                        <option value="volt">⚡ Volt - Power</option>
                        <option value="alchemist">🧪 Alchemist - Chemistry</option>
                        <option value="aegis">🛡️ Aegis - Safety</option>
                        <option value="argus">👁️ Argus - Vision</option>
                        <option value="maestro">👑 Maestro - Supervisor</option>
                    </select>
                </div>
                <div id="chat-messages" class="chat-messages"></div>
                <div class="chat-input">
                    <input type="text" id="user-input" placeholder="Ask me anything..."/>
                    <button id="send-btn">Send</button>
                </div>
            </div>
        `;
    },
    
    async setupEventListeners() {
        const sendBtn = document.getElementById('send-btn');
        const input = document.getElementById('user-input');
        
        sendBtn.onclick = async () => {
            const message = input.value;
            if (!message) return;
            
            const agentId = document.getElementById('agent-selector').value;
            const telemetry = await this.config.telemetrySource();
            
            this.addMessage('user', message);
            input.value = '';
            
            const response = await this.queryAgent(agentId, message, telemetry);
            this.addMessage('agent', response);
        };
    },
    
    async queryAgent(agentId, message, telemetry) {
        const response = await fetch(`${this.config.apiEndpoint}/api/agents/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                agent_id: agentId,
                message: message,
                telemetry: telemetry
            })
        });
        
        const data = await response.json();
        return data.response;
    },
    
    addMessage(role, text) {
        const messagesDiv = document.getElementById('chat-messages');
        messagesDiv.innerHTML += `
            <div class="message ${role}">
                <span class="role">${role === 'user' ? 'You' : 'Agent'}:</span>
                <span class="text">${text}</span>
            </div>
        `;
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }
};
```

---

### Pattern 5: Slack Bot Integration

**Use Case:** Team collaboration and monitoring

```python
from slack_bolt import App
from simulator import query_agents

app = App(token="xoxb-your-token")

@app.message("@agentops")
def handle_agent_query(message, say):
    """Respond to @agentops mentions"""
    query = message['text'].replace('@agentops', '').strip()
    
    # Get current telemetry
    telemetry = get_current_telemetry()
    
    # Query agents
    result = query_agents(query, telemetry)
    
    # Format response
    response = f"""
*Agent Response* ({result['execution_time_ms']} ms)
Workflow: {' → '.join(result['workflow_path'])}

{result['final_answer']}
"""
    
    say(response)

@app.command("/agent")
def handle_agent_command(ack, body, say):
    """Handle /agent slash command"""
    ack()
    
    agent_id = body['text'].split()[0] if body['text'] else 'maestro'
    query = ' '.join(body['text'].split()[1:])
    
    telemetry = get_current_telemetry()
    response = generate_agent_response(agent_id, query, telemetry)
    
    say(f"*{agent_id.upper()}*: {response}")

if __name__ == "__main__":
    app.start(port=3000)
```

---

### Pattern 6: Discord Bot Integration

```python
import discord
from discord.ext import commands
from simulator import query_agents, AGENT_PERSONAS

bot = commands.Bot(command_prefix='!')

@bot.command(name='ask')
async def ask_agent(ctx, agent_id: str, *, question: str):
    """Ask a specific agent a question
    
    Usage: !ask volt What's the power level?
    """
    if agent_id not in AGENT_PERSONAS:
        await ctx.send(f"Unknown agent. Available: {', '.join(AGENT_PERSONAS.keys())}")
        return
    
    telemetry = get_current_telemetry()
    response = generate_agent_response(agent_id, question, telemetry)
    
    persona = AGENT_PERSONAS[agent_id]
    embed = discord.Embed(
        title=f"{persona['avatar']} {persona['name']}",
        description=response,
        color=int(persona['color'].replace('#', ''), 16)
    )
    embed.add_field(name="Role", value=persona['role'])
    
    await ctx.send(embed=embed)

@bot.command(name='analyze')
async def full_analysis(ctx, *, query: str):
    """Run full multi-agent analysis
    
    Usage: !analyze Check system health
    """
    await ctx.send("🤖 Running multi-agent analysis...")
    
    telemetry = get_current_telemetry()
    result = query_agents(query, telemetry)
    
    embed = discord.Embed(
        title="Multi-Agent Analysis Complete",
        description=result['final_answer'],
        color=0x00f2fe
    )
    embed.add_field(name="Workflow", value=' → '.join(result['workflow_path']))
    embed.add_field(name="Execution Time", value=f"{result['execution_time_ms']} ms")
    
    await ctx.send(embed=embed)

bot.run('your-discord-token')
```

---

### Pattern 7: Microsoft Teams Bot

```python
from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount
from simulator import query_agents

class AgentOpsBot(ActivityHandler):
    async def on_message_activity(self, turn_context: TurnContext):
        query = turn_context.activity.text
        
        # Check for agent-specific command
        if query.startswith('/agent'):
            parts = query.split()
            agent_id = parts[1] if len(parts) > 1 else 'maestro'
            question = ' '.join(parts[2:])
            
            telemetry = get_current_telemetry()
            response = generate_agent_response(agent_id, question, telemetry)
            
            await turn_context.send_activity(f"**{agent_id}**: {response}")
        
        # Full workflow
        elif query.startswith('/analyze'):
            question = query.replace('/analyze', '').strip()
            
            telemetry = get_current_telemetry()
            result = query_agents(question, telemetry)
            
            message = f"""
**Multi-Agent Analysis**
Workflow: {' → '.join(result['workflow_path'])}
Time: {result['execution_time_ms']} ms

{result['final_answer']}
"""
            await turn_context.send_activity(message)
        
        else:
            await turn_context.send_activity(
                "Use `/agent <agent_id> <question>` or `/analyze <question>`"
            )
```

---

### Pattern 8: Jupyter Notebook Integration

**Use Case:** Data analysis, research, experimentation

```python
# Cell 1: Setup
%pip install -q google-generativeai
from simulator import query_agents, generate_agent_response
import pandas as pd
import matplotlib.pyplot as plt

# Cell 2: Load telemetry
telemetry_df = pd.read_csv('telemetry_log.csv')
current_telemetry = telemetry_df.iloc[-1].to_dict()

# Cell 3: Query specific agent
response = generate_agent_response(
    'volt',
    'Analyze power efficiency trends over the last hour',
    current_telemetry
)
print(response)

# Cell 4: Run full analysis
result = query_agents(
    'Complete diagnostic with all parameters',
    current_telemetry
)

# Display workflow
print("Workflow:", ' → '.join(result['workflow_path']))
print("\nAnalysis:")
print(result['final_answer'])

# Cell 5: Batch analysis
queries = [
    "Check power efficiency",
    "Analyze chemistry balance",
    "Assess thermal stability"
]

results = []
for query in queries:
    result = query_agents(query, current_telemetry)
    results.append({
        'query': query,
        'answer': result['final_answer'][:100] + '...',
        'time_ms': result['execution_time_ms']
    })

results_df = pd.DataFrame(results)
display(results_df)
```

---

### Pattern 9: Email Alert Integration

```python
import smtplib
from email.mime.text import MIMEText
from simulator import query_agents

def send_agent_alert(severity, telemetry):
    """Send email alert with AI analysis"""
    
    query = f"Emergency {severity} alert: Analyze current system state and provide immediate recommendations"
    
    result = query_agents(query, telemetry)
    
    msg = MIMEText(f"""
AgentOps Emergency Alert - {severity}

MULTI-AGENT ANALYSIS:
{result['final_answer']}

Workflow: {' → '.join(result['workflow_path'])}
Execution Time: {result['execution_time_ms']} ms

Current Telemetry:
- System Health: {telemetry['system_health_pct']}%
- Safety State: {telemetry['safety_state']}
- UV Power: {telemetry['power_kw']} kW
- pH: {telemetry['ph']}

This is an automated message from Lumen AgentOps.
""")
    
    msg['Subject'] = f'[{severity}] AgentOps Alert'
    msg['From'] = 'agentops@company.com'
    msg['To'] = 'operators@company.com'
    
    with smtplib.SMTP('smtp.company.com') as server:
        server.send_message(msg)

# Usage
if telemetry['system_health_pct'] < 80:
    send_agent_alert('CRITICAL', telemetry)
```

---

## 🔧 Best Practices

### 1. Error Handling

```python
from simulator import query_agents

def safe_agent_query(query, telemetry, retry=3):
    """Query agents with retry logic"""
    for attempt in range(retry):
        try:
            result = query_agents(query, telemetry)
            return result
        except Exception as e:
            if attempt == retry - 1:
                return {
                    'final_answer': f"Agent system temporarily unavailable: {str(e)}",
                    'workflow_path': ['error'],
                    'execution_time_ms': 0
                }
            time.sleep(1)  # Wait before retry
```

### 2. Response Caching

```python
from functools import lru_cache
import hashlib
import json

@lru_cache(maxsize=100)
def cached_agent_query(query_hash, telemetry_hash):
    """Cache agent responses for identical queries"""
    query = query_cache[query_hash]
    telemetry = telemetry_cache[telemetry_hash]
    return query_agents(query, telemetry)

def query_with_cache(query, telemetry):
    query_hash = hashlib.md5(query.encode()).hexdigest()
    telemetry_hash = hashlib.md5(json.dumps(telemetry, sort_keys=True).encode()).hexdigest()
    
    query_cache[query_hash] = query
    telemetry_cache[telemetry_hash] = telemetry
    
    return cached_agent_query(query_hash, telemetry_hash)
```

### 3. Rate Limiting

```python
from time import time, sleep

class RateLimiter:
    def __init__(self, max_calls=10, period=60):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
    
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            now = time()
            self.calls = [c for c in self.calls if now - c < self.period]
            
            if len(self.calls) >= self.max_calls:
                sleep_time = self.period - (now - self.calls[0])
                sleep(sleep_time)
            
            self.calls.append(time())
            return func(*args, **kwargs)
        
        return wrapper

@RateLimiter(max_calls=10, period=60)
def rate_limited_query(query, telemetry):
    return query_agents(query, telemetry)
```

### 4. Async Integration

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

executor = ThreadPoolExecutor(max_workers=5)

async def async_query_agents(query, telemetry):
    """Async wrapper for agent queries"""
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(
        executor,
        query_agents,
        query,
        telemetry
    )
    return result

# Usage in async context
async def handle_multiple_queries(queries, telemetry):
    tasks = [async_query_agents(q, telemetry) for q in queries]
    results = await asyncio.gather(*tasks)
    return results
```

---

## 📊 Monitoring & Analytics

### Track Agent Performance

```python
from datetime import datetime
import json

class AgentAnalytics:
    def __init__(self):
        self.queries = []
    
    def log_query(self, query, result):
        self.queries.append({
            'timestamp': datetime.now().isoformat(),
            'query': query,
            'workflow': result['workflow_path'],
            'execution_time_ms': result['execution_time_ms'],
            'complexity': result.get('complexity', 'unknown')
        })
    
    def get_statistics(self):
        return {
            'total_queries': len(self.queries),
            'avg_execution_time': sum(q['execution_time_ms'] for q in self.queries) / len(self.queries),
            'most_used_agents': self._count_agent_usage(),
            'complexity_distribution': self._count_complexity()
        }
    
    def _count_agent_usage(self):
        from collections import Counter
        all_agents = [agent for q in self.queries for agent in q['workflow']]
        return Counter(all_agents).most_common()

analytics = AgentAnalytics()

# Track queries
result = query_agents("Check health", telemetry)
analytics.log_query("Check health", result)

# Get stats
print(analytics.get_statistics())
```

---

## 🎓 Complete Example: Flask Web App

```python
from flask import Flask, request, jsonify, render_template
from simulator import query_agents, generate_agent_response, AGENT_PERSONAS

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('agent_chat.html', agents=AGENT_PERSONAS)

@app.route('/api/agents', methods=['GET'])
def get_agents():
    """List available agents"""
    return jsonify({
        'agents': list(AGENT_PERSONAS.keys()),
        'details': AGENT_PERSONAS
    })

@app.route('/api/query', methods=['POST'])
def query():
    """Full multi-agent workflow"""
    data = request.json
    result = query_agents(data['query'], data['telemetry'])
    return jsonify(result)

@app.route('/api/chat/<agent_id>', methods=['POST'])
def chat(agent_id):
    """Chat with specific agent"""
    data = request.json
    response = generate_agent_response(
        agent_id,
        data['message'],
        data['telemetry']
    )
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

---

**Ready to integrate? Choose your pattern and start building!**

For more examples, see:
- [WORKFLOW_EXAMPLES.md](WORKFLOW_EXAMPLES.md) - Real-world scenarios
- [GEMINI_ARCHITECTURE.md](GEMINI_ARCHITECTURE.md) - System architecture
- [README.md](README.md) - Quick start guide

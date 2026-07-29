"""
Main Application Server for Lumen AgentOps
Serves FastAPI REST APIs, WebSocket Telemetry Stream, and Static Web App Frontend.
"""

import asyncio
import json
import os
import time
from typing import List, Dict, Any
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel

from simulator import (
    UVPressSimulator,
    MultiAgentSystem,
    TelemetryData,
    FaultType,
    PRESS_CONFIG
)

app = FastAPI(
    title="Lumen AgentOps API",
    description="Multi-Agent System for Offset UV Printing Process Control",
    version="1.0.0"
)

# Shared global simulator & agent system
mas_system = MultiAgentSystem()

# Connected WebSocket clients
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in list(self.active_connections):
            try:
                await connection.send_text(message)
            except Exception:
                self.disconnect(connection)

manager = ConnectionManager()

# Background task for live telemetry simulation streaming
@app.on_event("startup")
async def start_simulation_loop():
    asyncio.create_task(simulation_background_loop())

async def simulation_background_loop():
    """Continuously steps press simulator and broadcasts telemetry over WebSockets at 2 Hz."""
    while True:
        try:
            telemetry, logs, avatars = mas_system.step(dt=0.5)
            payload = {
                "telemetry": telemetry.to_dict(),
                "agent_logs": logs,
                "avatars": [a.model_dump() for a in avatars],
                "timestamp": time.time()
            }
            await manager.broadcast(json.dumps(payload))
        except Exception as e:
            print(f"Simulation loop error: {e}")
        await asyncio.sleep(0.5)


# REST API Models
class FaultRequest(BaseModel):
    fault_type: str
    severity: float = 1.0
    duration_sec: float = 30.0

class SpeedRequest(BaseModel):
    speed_sph: float


# REST Endpoints
@app.get("/api/config")
def get_config():
    return PRESS_CONFIG

@app.get("/api/telemetry/current")
def get_current_telemetry():
    telemetry, _, avatars = mas_system.step(dt=0.0)
    return {
        "telemetry": telemetry.to_dict(),
        "avatars": [a.model_dump() for a in avatars]
    }

@app.post("/api/simulator/fault")
def inject_fault(req: FaultRequest):
    try:
        fault_enum = FaultType[req.fault_type]
    except KeyError:
        raise HTTPException(status_code=400, detail=f"Invalid fault_type: {req.fault_type}. Valid choices: {[f.value for f in FaultType]}")
    
    mas_system.simulator.inject_fault(
        fault_type=fault_enum,
        severity=req.severity,
        duration_sec=req.duration_sec
    )
    return {"status": "success", "message": f"Injected fault {fault_enum.value} with severity {req.severity} for {req.duration_sec}s"}

@app.post("/api/simulator/reset")
def reset_simulator():
    mas_system.simulator.reset()
    return {"status": "success", "message": "Simulator reset to normal operating baseline."}

@app.post("/api/simulator/speed")
def set_press_speed(req: SpeedRequest):
    mas_system.simulator.press_speed_sph = max(4000.0, min(16000.0, req.speed_sph))
    return {"status": "success", "speed_sph": mas_system.simulator.press_speed_sph}

@app.get("/api/agents/logs")
def get_agent_logs():
    return mas_system.supervisor.log_history


# WebSocket Endpoint
@app.websocket("/ws/telemetry")
async def websocket_telemetry(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Receive commands from frontend websocket if needed
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                if msg.get("command") == "inject_fault":
                    fault_str = msg.get("fault_type", "NONE")
                    if fault_str in FaultType.__members__:
                        mas_system.simulator.inject_fault(
                            FaultType[fault_str],
                            severity=float(msg.get("severity", 1.0)),
                            duration_sec=float(msg.get("duration", 30.0))
                        )
                elif msg.get("command") == "reset":
                    mas_system.simulator.reset()
            except Exception as parse_err:
                print(f"WebSocket command parse error: {parse_err}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)


# Mount static frontend directory
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    from fastapi.responses import Response
    return Response(status_code=204)

@app.get("/landing")
def read_landing():
    landing_path = os.path.join(static_dir, "landing.html")
    if os.path.exists(landing_path):
        return FileResponse(landing_path)
    return HTMLResponse("<h1>Landing page not found</h1>")

@app.get("/")
def read_root():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return HTMLResponse("<h1>Lumen AgentOps Backend API Running</h1><p>Frontend static files loading...</p>")


if __name__ == "__main__":
    import uvicorn
    print("Starting Lumen AgentOps Server on http://localhost:8000 ...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

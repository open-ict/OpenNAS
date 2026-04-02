from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="OpenNAS Control Plane", version="0.1.0")

class Node(BaseModel):
    node_id: str
    name: str
    profile: str
    status: str = "online"

_FAKE_DB: List[Node] = [
    Node(node_id="node-001", name="OpenNAS Demo Node", profile="x86-mini", status="online")
]

@app.get("/health")
def health():
    return {"status": "ok", "service": "opennas-control-plane"}

@app.get("/nodes", response_model=List[Node])
def list_nodes():
    return _FAKE_DB

@app.post("/nodes", response_model=Node)
def create_node(node: Node):
    _FAKE_DB.append(node)
    return node

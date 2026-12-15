"""Puente entre el loop síncrono (boto3) y un servidor MCP por stdio.

`mcp` 2.x es asíncrono. Aquí se levanta el cliente MCP en un hilo con su
propio event loop y se expone una API síncrona (`start`, `call_tool`,
`stop`) para que `src/main.py` no tenga que volverse async.

Solo se conecta a servidores locales por stdio: no hay puertos ni
tráfico de red, y el token de Gmail nunca sale de la máquina.
"""
from __future__ import annotations

import asyncio
import json
import threading

from mcp import Client, StdioServerParameters

# Claves de JSON Schema que Bedrock no necesita y que conviene no enviar.
_DROP_SCHEMA_KEYS = {"$schema", "$id", "$defs", "definitions", "title"}


class MCPClientError(RuntimeError):
    """El servidor MCP no arrancó, no responde o devolvió un error."""


def _clean_schema(node):
    if isinstance(node, dict):
        return {k: _clean_schema(v) for k, v in node.items() if k not in _DROP_SCHEMA_KEYS}
    if isinstance(node, list):
        return [_clean_schema(item) for item in node]
    return node


def _result_payload(result):
    """Convierte un CallToolResult de MCP en un dict serializable a JSON."""
    is_error = bool(getattr(result, "is_error", False))
    structured = getattr(result, "structured_content", None)
    if structured is not None and not is_error:
        return structured if isinstance(structured, dict) else {"resultado": structured}

    blocks = []
    texts = []
    for block in getattr(result, "content", []) or []:
        dumped = block.model_dump(mode="json", exclude_none=True)
        blocks.append(dumped)
        if dumped.get("type") == "text":
            texts.append(dumped.get("text") or "")

    text = "\n".join(t for t in texts if t)
    if is_error:
        return {"error": text or "La herramienta MCP devolvió un error."}

    if len(blocks) == 1:
        try:
            parsed = json.loads(text)
        except (ValueError, TypeError):
            return {"texto": text}
        return parsed if isinstance(parsed, dict) else {"resultado": parsed}
    return {"bloques": blocks}


class MCPToolClient:
    """Cliente MCP por stdio con métodos síncronos."""

    def __init__(self, command, args, cwd=None, env=None, name="mcp"):
        self._params = StdioServerParameters(
            command=command,
            args=list(args),
            cwd=str(cwd) if cwd else None,
            env=dict(env) if env else None,
        )
        self._name = name
        self._thread = None
        self._ready = threading.Event()
        self._error = None
        self._loop = None
        self._stop_event = None
        self._client = None
        self._tools = {}
        self._lock = threading.Lock()

    def start(self, timeout=30.0):
        if self._thread is not None and self._thread.is_alive():
            return self
        self._thread = threading.Thread(
            target=self._thread_main, name=f"{self._name}-mcp", daemon=True
        )
        self._thread.start()
        if not self._ready.wait(timeout):
            raise MCPClientError(
                f"El servidor MCP '{self._name}' no respondió en {timeout:.0f} s."
            )
        if self._error is not None:
            raise MCPClientError(
                f"No se pudo iniciar el servidor MCP '{self._name}': {self._error}"
            ) from self._error
        if self._client is None:
            raise MCPClientError(f"El servidor MCP '{self._name}' cerró al iniciar.")
        return self

    def _thread_main(self):
        try:
            asyncio.run(self._run())
        except BaseException as exc:  # noqa: BLE001 - se reporta en start()
            self._error = exc
            self._ready.set()

    async def _run(self):
        self._loop = asyncio.get_running_loop()
        self._stop_event = asyncio.Event()
        async with Client(self._params) as client:
            listed = await client.list_tools()
            self._tools = {tool.name: tool for tool in listed.tools}
            self._client = client
            self._ready.set()
            await self._stop_event.wait()
            self._client = None

    def stop(self, timeout=10.0):
        if self._loop is not None and self._stop_event is not None:
            try:
                self._loop.call_soon_threadsafe(self._stop_event.set)
            except RuntimeError:
                pass
        if self._thread is not None:
            self._thread.join(timeout)
            return not self._thread.is_alive()
        return True

    def call_tool(self, name, arguments=None, timeout=45.0):
        if self._client is None or self._loop is None:
            raise MCPClientError("El servidor MCP no está conectado.")
        with self._lock:
            future = asyncio.run_coroutine_threadsafe(
                self._client.call_tool(name, arguments or {}), self._loop
            )
            try:
                result = future.result(timeout)
            except Exception as exc:
                future.cancel()
                raise MCPClientError(
                    f"La herramienta MCP '{name}' falló o tardó más de {timeout:.0f} s: {exc}"
                ) from exc
        return _result_payload(result)

    def as_tools(self):
        """Dict nombre -> callable síncrono, para el loop de Bedrock."""
        return {
            name: (lambda _name=name, **kwargs: self.call_tool(_name, kwargs))
            for name in self._tools
        }

    def specs(self):
        """Lista de toolSpec de Bedrock armada desde los esquemas de MCP."""
        specs = []
        for tool in self._tools.values():
            schema = _clean_schema(
                tool.input_schema or {"type": "object", "properties": {}}
            )
            spec = {"name": tool.name, "inputSchema": {"json": schema}}
            if tool.description:
                spec["description"] = tool.description
            specs.append({"toolSpec": spec})
        return specs

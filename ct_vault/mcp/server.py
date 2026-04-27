"""Unified MCP Server - bridges existing servers"""

import logging
from typing import Dict, List, Any, Optional

logger = logging.getLogger(__name__)


class UnifiedMCPServer:
    """
    Unified MCP Server extending existing CompText MCP.
    
    Bridges vault operations with CompText ecosystem.
    """

    def __init__(self):
        """Initialize unified server"""
        self.base_server = None
        try:
            from comptext_mcp_server import CompTextMCPServer as BaseMCPServer
            self.base_server = BaseMCPServer()
            logger.info("Unified MCP Server initialized with CompText backend")
        except ImportError:
            logger.warning("CompText MCP Server not installed. Install with: pip install comptext-mcp-server")

    async def list_tools(self) -> List[Dict[str, Any]]:
        """List all available tools"""
        tools = []
        
        # Get base tools if available
        if self.base_server and hasattr(self.base_server, 'list_tools'):
            try:
                base_tools = await self.base_server.list_tools()
                tools.extend(base_tools if base_tools else [])
            except Exception as e:
                logger.warning(f"Error getting base tools: {e}")
        
        # Add vault tools
        vault_tools = [
            {
                'name': 'vault_store',
                'description': 'Store file in vault CAS',
                'inputSchema': {
                    'type': 'object',
                    'properties': {
                        'data': {'type': 'string'},
                        'filename': {'type': 'string'}
                    }
                }
            },
            {
                'name': 'vault_retrieve',
                'description': 'Retrieve file from vault by hash',
                'inputSchema': {
                    'type': 'object',
                    'properties': {
                        'hash': {'type': 'string'}
                    }
                }
            },
            {
                'name': 'vault_links',
                'description': 'Query wiki-style links',
                'inputSchema': {
                    'type': 'object',
                    'properties': {
                        'source_hash': {'type': 'string'}
                    }
                }
            },
            {
                'name': 'vault_loci',
                'description': 'Query MemPalace locations',
                'inputSchema': {
                    'type': 'object',
                    'properties': {
                        'palace': {'type': 'string'},
                        'wing': {'type': 'string'}
                    }
                }
            },
        ]
        
        return tools + vault_tools

    async def call_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Route tool calls"""
        if name.startswith('vault_'):
            return await self._handle_vault_tool(name, arguments)
        
        # Route to base server
        if self.base_server and hasattr(self.base_server, 'call_tool'):
            try:
                return await self.base_server.call_tool(name, arguments)
            except Exception as e:
                logger.error(f"Error calling base tool {name}: {e}")
                return {'error': str(e)}
        
        return {'error': f'Tool not found: {name}'}

    async def _handle_vault_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Handle vault-specific tools (Phase 1 stubs)"""
        return {
            'status': 'ok',
            'tool': name,
            'message': f'Vault tool {name} - Phase 1 stub implementation'
        }

"""x0tMQ: MAVLink v2 Post-Quantum Authentication Protocol.

Dependencies for the reference implementation:
  - src.x0tmq.*              (this package — framing, chunking, session, HKDF)
  - x0tta6bl4 monorepo PQC   (src.network.firstparty_vpn.mlkem + .mldsa)
      github.com/x0tta6bl4-ai/x0tta6bl4

Run:
    PYTHONPATH=/path/to/x0tta6bl4 python3 -m pytest tests/
"""

from .chunk import X0Chunker, X0_CHUNK_MSG_ID
from .frame import MavlinkV2Frame
from .session import X0SessionManager, X0_SESSION_INIT_ID, X0_SIGNED_CMD_ID, X0_SESSION_ACK_ID

__all__ = [
    "X0Chunker",
    "X0SessionManager",
    "MavlinkV2Frame",
    "X0_CHUNK_MSG_ID",
    "X0_SESSION_INIT_ID",
    "X0_SIGNED_CMD_ID",
    "X0_SESSION_ACK_ID",
]

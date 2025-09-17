from typing import Optional, Dict, Any
from pydantic import BaseModel

class AgentState(BaseModel):
    keyword: Optional[str] = None
    draft: Optional[Dict[str, Any]] = None   # {'title','html','meta_title','meta_desc'}
    post: Optional[Dict[str, Any]] = None    # {'id','slug','url','status'}
    logs: Optional[Dict[str, Any]] = None

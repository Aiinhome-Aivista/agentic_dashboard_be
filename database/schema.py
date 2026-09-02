from sqlalchemy import Column, Integer, String, Boolean
from database.db_config import Base

class Agent(Base):
    __tablename__ = "agents"
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String(255), index=True, nullable=False)
    agent_url = Column(String(255), nullable=False)
    agent_number = Column(Integer, nullable=False)
    image = Column(String(255), nullable=True)

    is_visible = Column(Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "agent_name": self.agent_name,
            "agent_url": self.agent_url,
            "agent_number": self.agent_number,
            "image": self.image,
            "is_visible": bool(self.is_visible) if self.is_visible is not None else True
        }

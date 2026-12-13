"""Shared event contracts: the domain-event base and the consumer/producer contracts."""

from core.shared.event.event import DomainEvent
from core.shared.event.handler import EventHandler, EventRecord
from core.shared.event.publisher import EventPublisher

__all__ = ["DomainEvent", "EventHandler", "EventPublisher", "EventRecord"]

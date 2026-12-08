"""Shared event contracts: the domain-event base and the consumer-side contracts."""

from core.shared.event.event import DomainEvent
from core.shared.event.handler import EventDispatcher, EventHandler, EventRecord

__all__ = ["DomainEvent", "EventDispatcher", "EventHandler", "EventRecord"]

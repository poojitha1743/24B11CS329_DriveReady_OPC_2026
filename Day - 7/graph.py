from typing import Literal

from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, CATALOG, save_order


class Order(BaseModel):
    """A clothing order taken from a customer's message."""
    name: str | None = Field(default=None, description="Customer's first name")
    item: Literal["cotton t-shirt", "denim jeans", "formal shirt", "summer dress", "hoodie", "kurta"] | None = Field(
        default=None, description="Exact catalogue item name, normalize plurals")
    size: Literal["S", "M", "L", "XL"] | None = Field(default=None, description="Clothing size: S, M, L or XL")
    qty: int | None = Field(default=None, description="How many pieces", ge=1)
    date: str | None = Field(default=None, description="Pickup date as the customer said it")


class ClothingStoreState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


def sales(state: ClothingStoreState) -> dict:  # Sales & Support: prepare a draft
    order = extractor.invoke(
        "Extract only an explicit clothing order. Never invent a missing name, item, size, "
        "quantity or date. Reject unsupported items or incomplete orders. Catalogue: "
        + str(CATALOG) + ". Customer message: " + state["message"]
    )
    if not order.name or not order.item or not order.size or not order.qty or not order.date:
        raise ValueError("Missing or unsupported order details")
    return {"order": {**order.model_dump(), "total": CATALOG[order.item] * order.qty}}


def owner_approval(state: ClothingStoreState) -> dict:  # pause and ask the owner
    decision = interrupt({"question": "Approve this order?", "order": state["order"]})
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: ClothingStoreState) -> dict:  # Operations: save only after a yes
    o = state["order"]
    save_order(o)
    return {"reply": f"Confirmed, {o['name']}! {o['qty']} x {o['item']} (size {o['size']}) for {o['date']}, Rs {o['total']}."}


def decline(state: ClothingStoreState) -> dict:
    return {"reply": "Sorry, we can't confirm this order right now. The owner will contact you shortly."}


def after_approval(state: ClothingStoreState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(ClothingStoreState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)
builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges("owner_approval", after_approval,
                              {"operations": "operations", "decline": "decline"})
builder.add_edge("operations", END)
builder.add_edge("decline", END)
graph = builder.compile(checkpointer=InMemorySaver())
